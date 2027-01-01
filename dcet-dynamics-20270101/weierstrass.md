# Recovering torus dynamics from one rough scalar function

The rough part of a single discounted orbit sum can determine an entire
discrete map. The strongest conclusion below holds for torus automorphisms.
For noninvertible coverings there is an exact ambiguity by translations that
are eventually killed. A stable direction can be missed at one differentiability
order and recovered at the next. On a four-torus the fourth order always
suffices, and the third can fail.

## W1. A universal experiment

On the smooth torus \(X=\mathbb R^d/\mathbb Z^d\), let
\[
 T x=Ax+a,\qquad A\in M_d(\mathbb Z),\qquad
 W(x)=\sum_{n\ge0}\lambda^n\phi(T^n x),\qquad 0<\lambda<1 .
\]
This is the unique bounded solution of \(W-\lambda W\circ T=\phi\).
The observation \(\phi\) is real and scalar. The time step stays fixed.

**Theorem W.** There is a residual set of \(\phi\) in
\(C^\infty(X,\mathbb R)\) for which all the conclusions below hold
simultaneously for **every** \(A,a\) and every indicated discount.
The same assertion holds in each real Banach space of Fourier series with
\(\sum_k e^{b|k|}|\widehat\phi(k)|<\infty\), \(b>0\).
Consequently a single real analytic observable can be fixed in advance.

* If \(\rho=\rho(A)\le1\), then \(W\) is smooth for every \(\lambda\).
* If \(\rho>1\), take \(\rho^{-1}<\lambda<1\). Write
  \(\alpha=-\log\lambda/\log\rho\) and let \(p+1\) be the largest Jordan
  block size at modulus \(\rho\). Then, uniformly in \(x\) as \(t\downarrow0\),
  \[
  \operatorname{osc}_{B(x,t)}W\asymp
  \omega(t):=t^\alpha(1+|\log t|)^{p\alpha}.
  \tag{W1}
  \]
  In particular \(W\) is nowhere differentiable. Both box dimensions of
  its graph are \(d+1-\alpha\).
* In the same regime \(\rho>1,\ \lambda\rho>1\), for any integer
  \(r\ge1\), any \(C^r\) self-map \(S\) of \(X\) and any
  \(0<\mu<1\), the exact inverse test is
  \[
  \begin{split}
  W-\mu W\circ S\in C^r
  \quad\Longleftrightarrow\quad&
  \mu=\lambda^m\quad\text{for an integer }m\ge1,\\
  & Sx-T^m x\in H_A+\pi E_{<1/(\lambda\rho^r)}
       \quad\text{for all }x .
  \end{split}
  \tag{W2}
  \]
  Here \(\pi:\mathbb R^d\to X\) is projection,
  \(H_A=\bigcup_{j\ge0}\ker(A^j:X\to X)\), and \(E_{<u}\) is the real
  sum of the generalized eigenspaces of \(A\) with modulus strictly below
  \(u\). Equality at the threshold is excluded.
* If \(S\) is \(C^1\) and the left side of (W2) is weakened to
  \(W-\mu W\circ S\) having oscillation \(o(\omega(t))\) at each point,
  replace \(E_{<1/(\lambda\rho^r)}\) by \(E_{<1}\). The pointwise condition
  then automatically holds uniformly.

All the inverse tests are unchanged by adding any \(C^r\) function to \(W\)
at order \(r\). They transport by \(C^r\) diffeomorphisms of the domain. In
particular the reconstruction uses neither the seed, the affine coordinates
of the original presentation, nor an assumption that the competing map is
affine or locally invertible.

For a fixed \(d\), one may take a **single discount** for the whole experiment.
Only finitely many monic integer polynomials of degree \(d\) have all roots
in the closed disk of radius 2, by the elementary symmetric function bounds.
Thus the smallest spectral radius \(\rho_d>1\) of an integer matrix of this
size exists. Any \(\lambda_d\in(1/\rho_d,1)\) works.

For affine torus maps, \(h_{\rm top}(T)=\sum_{|\eta|>1}\log|\eta|\), counted
with multiplicity. Indeed, for sufficiently small \(\epsilon\), differences
in a length-\(N\) Bowen ball lift to vectors satisfying
\(\max_{0\le j<N}|A^j v|<\epsilon\). Taking
\((1+\|A\|)\epsilon<1\) prevents a lattice jump. In the expanding subspace
the last constraint controls all preceding ones up to a constant, by bounded
inverse powers. On the complementary subspace the powers grow at most
polynomially. Thus the ball volume has exponential rate
\(-\log|\det(A|_{E_{>1}})|\), with the determinant here taken only on the
expanding subspace. Packing and covering by these translates gives the formula.
For \(\rho\le1\) the same polynomial growth permits termwise differentiation
of every order. This proves the zero-entropy assertion. Combined with (W1),
one fixed experiment distinguishes zero from positive entropy by smoothness
versus nowhere differentiability.

## W2. What is recovered, and why four derivatives can matter

The largest admissible \(\mu\) is \(\lambda\). Every other one is a positive
integer power. This resolves the ambiguity between a primitive step and its
iterates within this observation class. The oscillation law also gives
\(\rho=\lambda^{-1/\alpha}\) and the largest top Jordan size. For example,
if \(\lambda\) is fixed, the graph box dimension alone cannot distinguish
the entropies of \(\operatorname{diag}(2,1)\) and
\(\operatorname{diag}(2,2)\).

The product of the nonzero eigenvalues of \(A\), up to sign, is a nonzero
integer. Each nonzero eigenvalue therefore has modulus at least
\(\rho^{1-d}\). Since \(\lambda\rho>1\), order \(r=d\) in (W2) leaves
only \(H_A\). If \(\det A\ne0\), this is countable. Continuity and connectedness
force exactly
\[
 Sx=T^m x+c,\qquad c\in H_A .
 \tag{W3}
\]
All these possibilities occur, since after finitely many more iterates the
shift disappears. They are translation-conjugate to \(T^m\). Indeed
\((I-A^m)\sum_{j=0}^{J-1}A^{mj}c=c\) for large \(J\).
For a toral automorphism \(H_A=0\), so the primitive map itself is unique.
In particular two such rough functions agreeing modulo \(C^d\) after a
\(C^d\) coordinate change force conjugacy of the primitive automorphisms.
More generally this applies to smooth conjugates of the affine models when
the chosen observations are transported too.

Even the weaker oscillation test recovers the induced map on first homology
for every nonsingular \(A\). In the singular case put
\(K=\ker(A^d:\mathbb Z^d\to\mathbb Z^d)\).
Among the primitive solutions, the image of every difference of induced
homology maps lies in \(K\). In fact a continuous lift of the difference
along a loop has constant projection modulo \(E_{<1}\), since the possible
projections form a countable set, as shown in W5 below. An integral vector
in \(E_{<1}\) tends to zero under \(A^j\) and is eventually zero. Conversely
every integral matrix with columns in \(K\) can be added to \(T\) in (W2).
Hence the subgroup generated by all images of these differences is exactly
\(K\), and the common action on \(\mathbb Z^d/K\) recovers all nonzero
eigenvalues and the entropy. This conclusion is about the affine source
class. If \(A\) is singular, a competing smooth \(S\) can have arbitrary
extra dynamics in a collapsed coordinate.

**Optimality of the integer order.** For \(d\ge2\) take the integral companion
matrix of \(z^d-Nz+1\) for large \(N\). It is unimodular. One root is
\(\sigma\sim1/N\) and the others have modulus asymptotic to
\(N^{1/(d-1)}\). This follows by scaling \(z=N^{1/(d-1)}u\), where the
limiting roots of \(u^d-u\) are simple, and substituting the small root in
the original equation. For every fixed \(\lambda\in(0,1)\) and all large
\(N\), one has
\[
 \lambda\rho>1,\qquad \lambda\sigma\rho^{d-1}<1<\lambda\sigma\rho^d .
\]
Translation of \(T\) by a small nonzero stable vector therefore passes
order \(d-1\) and fails order \(d\). A smooth displacement varying along
this line also passes order \(d-1\). One may choose it with large derivative,
so the competing map need not even be locally invertible. In dimension four
the example uses \(z^4-Nz+1\).

## W3. Constructing a dense set of detectable probes

The proof gives explicit trigonometric probes for each \(A\) and then
removes their dependence on \(A\) by a robust density argument.
Fix \(A\) with \(\rho>1\). Work uniformly for \(\lambda\) in a compact
interval \(I\subset(1/\rho,1)\), \(1/M\le\mu<1\), and
\(\sup\|DS\|\le M\), with \(M>1\). Fix an integer \(r\ge1\).

Put \(B=A^{\mathsf T}\), \(R_n=\rho^n(n+1)^p\). Real Jordan form gives
a surjection \(L:\mathbb R^d\to V\) and an isometry \(U\) in a suitable
Euclidean norm on \(V\subset\mathbb R^d\), with
\[
 B|_V=\rho U,\qquad R_n^{-1}B^n=U^n L+o(1).
 \tag{W4}
\]
Here \(V\) consists of the leading eigenvectors of the largest top blocks.
The leading coefficient on each such block comes from the \(p\)-th
binomial term in its power. All omitted terms tend to zero after scaling.
In particular if \(U^n\to Q\) along a subsequence then
\(R_n^{-1}B^{n+\ell}\to(\rho U)^\ell QL\) for every fixed
\(\ell\in\mathbb Z\).

Start with an arbitrary real trigonometric polynomial \(P\). Choose
a unimodular basis \(k_1,\ldots,k_d\) of the frequency lattice, with
\(Lk_i\ne0\), and integers \(h_i\ge2\). Add to \(P\) the arbitrarily small
polynomial
\[
 2\delta\sum_{i=1}^d
   \left(\cos(2\pi k_i\cdot x)
   +\cos(2\pi h_i k_i\cdot x+\pi/2)\right),\qquad \delta>0.
 \tag{W5}
\]
Call the resulting polynomial \(P_*\). We require that, among the nonzero
projected frequencies of \(P_*\) multiplied by all powers of \(\rho U\),
each added tower is disjoint from the other towers, with positive and
negative signs distinguished. Moreover the only ordered pairs \(v,h_i v\)
in that set must be the matched fundamental and harmonic for \(i\), with
the same sign and power.

Here are details of feasibility. Use the norm in (W4) and view lengths
modulo multiplication by \(\rho^\mathbb Z\). First choose the \(h_i\) so
that their classes and inverse classes are all distinct, different from
1, and avoid every ratio of nonzero projected lengths in \(P\).
At each choice the forbidden positive integers lie in finitely many
geometric sequences, including square-root sequences to avoid self-inverses,
so only \(O(\log H)\) choices up to \(H\) are excluded. Next choose the
basis so the lengths of \(Lk_i,h_iLk_i\) avoid all coincidences and all
ratios \(h_j^{\pm1}\) with previously chosen or original lengths, except
for the required pair. For \(d\ge2\), start with a basis vector \(u\) with
\(Lu\ne0\). Replace a different basis vector \(v\) by \(v+Nu\) as the
first chosen vector. Its projected length grows linearly and is eventually
strictly increasing, so again only \(O(\log H)\) integers up to \(H\) are
excluded. Use this first chosen vector for the remaining elementary column
additions. These operations preserve unimodularity.

For \(d=1\) the basis cannot be moved this way. Instead take **two**
positive coprime integers \(k_1,k_2\) satisfying the length conditions,
choosing \(k_2\equiv1\bmod k_1\) after \(k_1\) is chosen. Use a separate
harmonic for each. In every dimension the selected \(k_i\) generate the
whole lattice. Only generation, and thus the estimate
\[
 d_X(y,z)\le C\max_i |e(k_i\cdot y)-e(k_i\cdot z)|,\qquad
 e(t)=\exp(2\pi i t),
 \tag{W6}
\]
will be used below. For an explicit probe with no initial \(P\), one
fundamental \(k_1=1\) suffices in dimension one.

We prove the conclusions for every
\[
 \phi=P_*+\psi,\qquad
 \|\psi\|_*:=\sum_{k\in\mathbb Z^d}(1+|k|)^{r+2}
               |\widehat\psi(k)|<\varepsilon ,
 \tag{W7}
\]
for sufficiently small \(\varepsilon>0\) depending on the fixed data.
This defines open neighborhoods in both stated function spaces, and their
union over \(P\) and \(\delta\) is dense by Fourier truncation. Intersect
these open dense sets over the countably many \(A,r,M\) and a compact
interval exhaustion of \((1/\rho,1)\). Baire's theorem then gives the
simultaneous assertion. Translations \(a\) and maps \(S\) will require no
countability restriction.

## W4. Tangents fix the time step and the asymptotic displacement

Divide the increment at \(x+u/R_n\) by \(\lambda^n\). Along a subsequence
with \(U^n\to Q\) and \(T^{n+\ell}x\to y_\ell\) for every
\(\ell\in\mathbb Z\), the limit is
\[
 F_Y(u)=\sum_{\ell\in\mathbb Z}\sum_k
 \lambda^\ell \widehat\phi(k)e(k\cdot y_\ell)
 \left[e\!\left((\rho U)^\ell QLk\cdot u\right)-1\right].
 \tag{W8}
\]
The points \(x\) can vary with \(n\). Convergence is locally uniform.
For \(\ell\ge0\) use \(2\lambda^\ell\), and for \(\ell<0\) use
\(C|k||u|(\lambda\rho)^\ell\), since
\(R_{n+\ell}/R_n\le \rho^\ell\) there. The same bounds give at most
linear growth in \(u\). Off frequency zero the distributional Fourier
transform is the sum of the displayed atoms, with locally finite total
variation. Indeed, on \(|v|\ge c>0\) a negative \(\ell\) can contribute
only when \(1\le C_c|k|\rho^\ell\). In particular on such sets the
contribution of \(\psi\) has total variation at most \(C_c\varepsilon\).
The bound also holds after composing \(F_Y\) with any linear map of norm
at most \(M\), with the constant now depending on \(M\).

Every tangent is nonconstant. The atom at \(QLk_i\) has modulus at least
\(\delta-C\varepsilon\) by construction. This also gives the uniform lower
bound in (W1). Otherwise choose balls \(B(x_j,t_j)\) with oscillation
\(o(\omega(t_j))\) and \(n_j\) with \(R_{n_j}^{-1}\asymp t_j\). Since
\(\omega(t_j)\asymp\lambda^{n_j}\), advance \(n_j\) by integers
\(b_j\to\infty\) sufficiently slowly that the oscillation is still
\(o(\lambda^{n_j+b_j})\). A subsequence then gives a zero tangent on every
bounded set, a contradiction. The upper bound follows from the summable
estimates for (W8). Covering the base by cubes of side \(t\), each requiring
order \(\omega(t)/t\) vertical boxes by continuity and (W1), proves the
box dimension formula. No Hausdorff dimension formula is assumed here.

Suppose next that \(W-\mu W\circ S\) has oscillation \(o(\omega(t))\)
at a point \(x\). Write \(D=DS(x)\). Along any joint subsequence of the
two orbit sequences at \(x\) and \(Sx\), (W8) gives
\[
 F_Y(u)=\mu F_Z(Du),\qquad z_\ell=\lim T^{n+\ell}Sx .
 \tag{W9}
\]
Linearizing \(S\) here is valid by locally uniform convergence of the
rescaled increments. The left Fourier support spans \(V\) by the atoms
at \(QLk_i\). The right is contained in \(D^{\mathsf T} V\). Consequently
\(D^{\mathsf T}\) sends \(V\) bijectively to itself. Its action on the
other directions need not be invertible.

The two left atoms at \(QLk_i,h_i QLk_i\) must both come from atoms of
the polynomial \(P_*\) on the right, because the entire error there is
\(O_M(\varepsilon)\). Their preimages have the same ratio \(h_i\).
Since \(Q\) commutes with \(U\), the choice in W3 forces the two preimages
to be
\[
 s_i(\rho U)^{j_i} QLk_i,\qquad
 s_i h_i(\rho U)^{j_i} QLk_i,\qquad s_i=\pm1 .
\]
In particular there is no other polynomial term at either preimage.
Comparing moduli gives \(|1-\mu\lambda^{j_i}|\le C_M\varepsilon/\delta\).
All \(j_i\) are the same integer \(-m\), with \(m\ge0\) bounded in terms
of \(I,M\), after shrinking \(\varepsilon\). This uses the uniform gap
between neighboring powers near 1, and \(\mu<1\). Write
\(t_*=\mu\lambda^{-m}\), which is close to 1. Comparison of the fundamental
phases gives
\[
 e(k_i\cdot y_0)=t_* e(s_i k_i\cdot z_{-m})+O_M(\varepsilon/\delta).
\]
The harmonic phases give the same relation with the exponent multiplied
by \(h_i\) and with the extra factor \(s_i\) on the right, due to the
phase \(\pi/2\) in (W5). Raising the first phase relation to the \(h_i\)-th
power excludes \(s_i=-1\) for sufficiently small \(\varepsilon\).
It follows on the spanning set, and thus on \(V\), that
\[
 D^{\mathsf T}|_V=(\rho U)^m .
 \tag{W10}
\]

There is no approximation in the final comparison. Define
\(\widetilde z_\ell=z_{\ell-m}\) and
\(\mathcal D=\sup_\ell d_X(y_\ell,\widetilde z_\ell)\).
Compare atoms in (W9) at \((\rho U)^j QLk_i\), dividing by \(\lambda^j\).
By (W10), the same error coefficients occur on both sides at the same
relative indices, with the two sequences \(Y,\widetilde Z\).
Thus for **all** \(i,j\)
\[
 \delta |e(k_i\cdot y_j)-t_*e(k_i\cdot\widetilde z_j)|
 \le C\varepsilon\left(|1-t_*|+\mathcal D\right).
 \tag{W11}
\]
For detail, a remaining index \((\ell,k)\) on the left must satisfy
\((\rho U)^{\ell-j}Lk=Lk_i\). The factor \(\lambda^{\ell-j}\) is at
most 1 when \(\ell\ge j\), and at most \(C|k|\) otherwise. Each \(k\)
has at most one possible relative index by the norm. The phase difference
costs at most \(|1-t_*|+C|k|\mathcal D\), as controlled by (W7).
The square of the left phase difference in (W11), before multiplying by
\(\delta^2\), equals
\((1-t_*)^2+t_*|e(k_i\cdot y_j)-e(k_i\cdot\widetilde z_j)|^2\).
Using (W6) and taking suprema forces \(t_*=1\) and \(\mathcal D=0\).
In particular \(\mu=\lambda^m\) with \(m\ge1\).

Every subsequence admits such a further subsequence. The integer \(m\) is
unique from \(\mu\). The equality \(y_0=z_{-m}\) therefore proves
\[
 A^n\Delta(x)\longrightarrow0\ \text{in }X,\qquad
 \Delta(x)=Sx-T^m x.
 \tag{W12}
\]
This argument at one point applies at every point of the stated inverse
tests, since a \(C^1\) defect in particular has the required little-oh
oscillation.

## W5. Stable lifts and the differentiability threshold

A point \(v\in X\) satisfies \(A^n v\to0\) precisely when
\(v\in H_A+\pi E_{<1}\). Indeed, the small lifts \(v_n\to0\) of \(A^n v\)
satisfy \(v_{n+1}=Av_n\) eventually, since the discrepancy is integral and
tends to zero. Hence \(v_N\in E_{<1}\) for large \(N\). Its component in
the generalized zero eigenspace can be removed by taking \(N\) larger.
Invert \(A^N\) on the remaining stable space to obtain the decomposition.
The converse is immediate.

For any \(u>0\), a continuous \(\Delta\) with image in
\(H_A+\pi E_{<u}\) admits, on each connected lift chart, the form
\[
 \Delta(x)=c+\pi s(x),\qquad c\in H_A,\quad s(x)\in E_{<u}.
 \tag{W13}
\]
Indeed the projections of lifts of \(H_A\) to
\(\mathbb R^d/E_{<u}\) form a countable set. For each \(j\) and lattice
vector \(l\), the solutions of \(A^j v=l\) differ by a subspace contained
in the generalized zero eigenspace. The projected lift of \(\Delta\) is
continuous and hence constant. Its variable part \(s\) inherits the
regularity of \(\Delta\).

With \(\mu=\lambda^m\), the first \(m\) terms of \(W\) and a further finite
prefix are \(C^r\) on such a chart. The remaining defect is
\[
 \lambda^m\sum_{j\ge J}\lambda^j
 \{\phi(T^{j+m}x)-\phi(T^{j+m}x+A^j s(x))\},
 \tag{W14}
\]
where \(A^J c=0\). For \(s\) in \(E_{<1/(\lambda\rho^r)}\), choose
\(\theta<1/(\lambda\rho^r)\) above its spectral moduli. On any smaller
compact chart the braces have \(C^r\) norm at most \(C R_j^r\theta^j\)
by the integral mean value formula and the chain rule. This proves
sufficiency in (W2). For the weak test take \(\theta<1\) above the stable
moduli. The oscillation of the braces is at most
\(C\theta^j\min(1,t R_j)\). The sum without \(\theta^j\) is
\(O(\omega(t))\) by W4. Removing any fixed prefix and then letting the
prefix grow gives \(o(\omega(t))\), uniformly by a finite chart cover.

It remains to exclude stable directions **at or above** the differentiability
threshold. Work in one chart with (W13) at \(u=1\), as forced by W4. The
generalized zero part vanishes from (W14) for large \(J\). Suppose a
nonzero component with modulus \(\sigma\ge1/(\lambda\rho^r)\) occurs.
Take the largest such modulus occurring anywhere on this chart and the
largest active Jordan power \(q\) there. Put \(P_j'=\sigma^j(j+1)^q\).
The same Jordan calculation as in (W4), now on the active stable subspace,
gives
\[
 A^j s(x)/P_j'=U_\sigma^j w(x)+o(1),
 \tag{W15}
\]
locally uniformly. The vector \(w\) is continuous, not identically zero,
and \(U_\sigma\) is an isometry in an adapted norm on its range. This
formula follows by restricting to blocks of smaller modulus and to
vectors of height at most \(q+1\) at modulus \(\sigma\). There are only
finitely many possible choices of the modulus and height for this \(A\).

Choose \(x_0\) with \(w(x_0)\ne0\) and a smooth nonnegative bump \(\chi\)
of integral 1 supported so near \(x_0\) that
\(\|w(x)-w(x_0)\|\le\|w(x_0)\|/4\) there. Let
\(b_0=\|w(x_0)\|\). At the frequency
\(\xi_{i,n}=B^{n+m}k_i\), test the local defect against
\(\chi(x)e(-\xi_{i,n}\cdot x)\,dx\), working in a lifted chart.
The Fourier transform of a compactly supported \(C^r\) function is
\(o(|\xi|^{-r})\) by the Riemann–Lebesgue lemma applied to its derivatives.
Since \(|\xi_{i,n}|\asymp R_n\), the result must be
\[
 o(R_n^{-r})=o(\lambda^n P_n'),
 \qquad (\lambda\sigma\rho^r)^n(n+1)^{q+pr}\ge1.
 \tag{W16}
\]

The term of \(P_*\) with \(j=n,k=k_i\) contributes, up to a common fixed
factor \(\lambda^m\) and a phase of modulus one,
\[
 \delta\lambda^n
 \int\chi(x)\{1-e(k_i\cdot A^n s(x))\}\,dx .
 \tag{W17}
\]
After division by \(\lambda^n P_n'\), the maximum of the moduli in (W17)
over \(i\) is at least \(c_0\delta b_0\) for large \(n\), with \(c_0>0\)
independent of \(s,\chi\). Indeed the linear term is
\(-2\pi i k_i\cdot U_\sigma^n\int\chi w\), the quadratic remainder is
\(o(1)\), and the \(k_i\) span.

Here are the error estimates needed to keep this lower bound under the
perturbation (W7). For a general term \((j,k)\), its oscillatory factor
after testing has frequency \(B^{j+m}k-\xi_{i,n}\). Its modulating function
\[
 \chi(x)\{1-e(k\cdot A^j s(x))\}
\]
has \(C^r\) norm at most \(C_{\chi,s}(1+|k|)^r\), uniformly in \(j\).
For all terms with frequency difference at least \(cR_n\), integration
by parts and dominated convergence give a **total** \(o(R_n^{-r})\).
Indeed each fixed term gives little-oh and the majorant after multiplication
by \(R_n^r\) is summable by (W7) and \(\sum_j\lambda^j<\infty\).

For the finitely many Fourier modes of \(P_*\) all terms other than (W17)
with \(j\le n+C_1\) have such a gap for sufficiently small \(c>0\) and
large \(n\), for any fixed \(C_1\). When \(j-n\to-\infty\) this follows
from the growth bound. For each remaining fixed offset it follows by (W4)
and the disjointness in W3, including modes with \(Lk=0\). For modes
with \(Lk\ne0\), large positive \(j-n\) also give this gap. Modes with
\(Lk=0\) might instead reach \(\xi_{i,n}\) at much later times. Their
remaining absolute sum, divided by \(\lambda^n P_n'\), is bounded by
\[
 C_{P_*,s}\sum_{\ell>C_1}(\lambda\sigma)^\ell(1+\ell)^q ,
\]
which tends to zero as \(C_1\to\infty\). This gives a negligible polynomial
remainder without any separation assumption on its slower modes.

For the terms of \(\psi\) left after the gap estimate, one necessarily
has \((1+|k|)R_j\ge c' R_n\) with a uniform \(c'>0\). Here \(m\) is bounded,
and \(c\) can always be taken below half the lower bound for
\(|\xi_{i,n}|/R_n\). Finitely many fixed \(j\) together contribute
\(o(R_n^{-r})\) since the corresponding composed functions are \(C^r\)
and their large-gap parts already satisfy that estimate. For large \(j\),
(W15) bounds the absolute integral of the modulating function by
\(C b_0 |k| P_j'\), with \(C\) independent of \(s,\chi\).
If \(j<n\), the remaining condition implies
\(\rho^{n-j}\le C(1+|k|)\). Therefore
\[
 \sum_{\substack{j<n\\ (1+|k|)R_j\ge c'R_n}}
       \frac{\lambda^jP_j'}{\lambda^nP_n'}
 \le C(1+|k|)^r ,
 \tag{W18}
\]
because \((\lambda\sigma)^{-1}\le\rho^r\).
For \(j\ge n\) the unrestricted ratio sum is bounded by
\(\sum_{\ell\ge0}(\lambda\sigma)^\ell(1+\ell)^q\).
The total normalized error is consequently at most
\(C b_0\varepsilon+o(1)\). All constants multiplying \(\varepsilon\)
can be chosen uniformly for \(I,M\) and the finitely many possible
\(\sigma,q\) and \(m\). Constants depending on \(\chi,s\) occur only in
terms tending to zero.

Choosing \(\varepsilon\) small compared with \(\delta\) contradicts (W16).
This proves necessity at every integer order, including the exact threshold,
and completes Theorem W.

## W6. Calibrated values can identify the map from finitely many sites

In (W2) the seed is unknown and smooth changes to the result are discarded.
Keeping the absolute values and knowing the common seed changes the inverse
problem. For example, for nonsingular \(A\) and exact \(W\), (W3) leaves
no ambiguity if every nonconstant Fourier coefficient of \(\phi\) is nonzero.
Indeed \(W\circ T=W\circ(T+c)\) implies \(W(y)=W(y+c)\) by surjectivity.
When \(A\) is nonunimodular, the Fourier coefficients of \(W\) outside
\(A^{\mathsf T}\mathbb Z^d\) equal those of \(\phi\) and these frequencies
generate the whole lattice. Thus \(c=0\). The next result goes further
and needs no entropy condition.

**Theorem WX.** Let \(X\) be a connected compact real analytic manifold.
Consider a countable collection of smoothly parametrized families of
self-maps \(T:X\to X\), each map real analytic in \(x\), with at most \(P\)
real parameters per family. The dependence on parameters and \(x\) is
jointly smooth. Equip \(X\) with a smooth Riemannian metric. Restrict
attention to maps with Lipschitz constant at most \(L>1\) and to
\(0<\lambda\le\lambda_*<1\). Choose
\[
 0<\gamma\le1,\qquad \lambda_* L^\gamma<1,\qquad
 Q_0>2P/\gamma+2,\quad Q_0\in\mathbb N.
 \tag{W19}
\]
For almost every tuple of \(Q_0\) starting sites (smooth volume), a
residual set of common scalar seeds \(\phi\in C^\infty(X,\mathbb R)\)
makes the map
\[
 (T,\lambda)\longmapsto
 \left(\sum_{j\ge0}\lambda^j\phi(T^j x_i)\right)_{i=1}^{Q_0}
 \tag{W20}
\]
injective on all such **nonconstant** maps and discounts. It also
distinguishes each such pair from every allowed constant-map pair within
the chosen families. The \(+2\)
can be dropped for a discount fixed in advance. The assertion holds
also in the analytic Fourier Banach spaces of W1 on a torus.
Equivalent parameters describing the same map are counted once.

Consequently a single generic smooth seed identifies all nonconstant
members of a countable union of finite-dimensional families from the
whole function, with no uniform bounds on dimension, Lipschitz constant
or discount. Use countably many bounded subproblems, including comparisons
between families. Examples include all affine torus maps and, on the
Riemann sphere, all nonconstant rational maps of arbitrary finite degree
by coefficient charts. On the four-torus with \(\|A\|\le2\) and
\(\lambda\le3/4\), take \(P=4,L=2,\gamma=0.41\). Then **22** starting
sites suffice for the map and unknown discount. The estimate need not be
optimal. For \(T(x)=c\) the answer is always
\(\phi(x)+\lambda\phi(c)/(1-\lambda)\), so a single scalar seed really can
fail to distinguish constant maps.

**Proof.** Fix two distinct pairs \((T,\lambda),(S,\mu)\), at least one map
nonconstant. The signed orbit measures
\[
 \nu_x=\sum_{j\ge1}\lambda^j\delta_{T^j x}
              -\sum_{j\ge1}\mu^j\delta_{S^j x}
 \tag{W21}
\]
describe differences in (W20), since the zeroth terms cancel. First collect
coefficients of identical powers as maps on all of \(X\). There is a
nonconstant map \(F\) with nonzero net coefficient. Otherwise both first
powers must be nonconstant and each must occur among the other map's powers,
so \(T=S^a\) and \(S=T^b\) for positive integers \(a,b\). If \(ab=1\),
then \(T=S\), and changing the discount strictly changes the coefficient
at the first power. If \(ab>1\), then \(T=T^{ab}\) and \(S=S^{ab}\).
Each sequence of positive powers cycles from its first entry, with no
constant powers. In a cycle of length \(k\) the distinct weights are
\(\lambda^j/(1-\lambda^k)\), \(1\le j\le k\), and the unique maximum is
the first power. Equality of the two weighted lists therefore identifies
the first power and, by the total mass, the discount. Both alternatives
contradict distinctness.

Call a site \(x_i\) bad for this choice of \(F\) if

* \(F(x_i)=G(x_i)\) for another positive power \(G\) distinct as a map, or
* \(F(x_i)=G(x_j)\) for a positive power \(G\) of either map and \(j<i\).

At every other site \(\nu_{x_i}\) has a nonzero atom at \(F(x_i)\)
absent from all earlier measures. These good rows are linearly independent,
by taking the last nonzero row in any putative relation. This tests actual
atoms, even if the countable supports are dense.

Write \(p_0\le2P\) for the dimension of the pair of map parameter charts,
excluding the two discounts. For almost every tuple of sites, parameter
pairs with \(b\) specified bad indices are covered by countably many smooth
submanifolds of dimension at most \(p_0-b\), and are absent if \(b>p_0\).
To see this, first fix the powers and offending equalities at those
indices. In target coordinates at each equality, some scalar difference
is analytic in \(x_i\) and not identically zero near the point, by
connectedness and real analytic continuation. For an earlier-site
equality use nonconstancy of \(F\). Some derivative in \(x_i\) of one
order below the first nonvanishing order vanishes there with nonzero
gradient in \(x_i\). Choose this derivative as one defining equation.
The \(b\) gradients have independent pivots ordered by the site index,
since each equation depends only on that site, earlier sites and the
parameters. The resulting regular zero sets cover the incidence in
parameter-times-site space by countably many smooth codimension-\(b\)
manifolds, using countable charts and derivative choices. Sard's theorem
for their projections to the tuple gives the claimed dimension after
slicing. This step uses only finite iterates. Analyticity of the discounted
sum itself would generally fail.

For a fixed tuple with this property, restrict to one such parameter
manifold, with \(Q_0-b\) good rows at the parameter pair under consideration.
For any smooth seed, evaluation on these rows is locally \(\gamma\)-Hölder
in the map parameters and Lipschitz in the two discounts. Indeed the
distance between corresponding iterates at nearby parameters a distance
\(t\) apart is at most \(C\min(1,L^j t)\) on compact charts. Use
\(\min(1,L^j t)\le L^{j\gamma}t^\gamma\) and (W19). The estimate holds
on the restricted parameter set even when the Lipschitz bound does not
hold outside it.

By independence of the rows, there are \(Q_0-b\) smooth functions
\(\phi_l\) whose evaluation matrix \(M\) under those rows is invertible.
Smooth functions are dense in continuous functions and separate finite
signed measures. On a torus one can take individual real trigonometric
basis functions. Shrink to compact parameter pieces where the determinant
stays away from zero. For any initial seed \(\phi_0\), perturbation by
\(\sum_l u_l\phi_l\) can yield zero differences on these rows only for
\[
 u=-M^{-1}(\nu_{x_i}(\phi_0))_{i\ {\rm good}} .
\]
This image has Lebesgue measure zero in \(\mathbb R^{Q_0-b}\).
Indeed covers at mesh \(\epsilon^{1/\gamma}\) in the map parameters and
\(\epsilon\) in the discounts require at most
\(O(\epsilon^{-(p_0-b)/\gamma-2})\) boxes of image diameter \(O(\epsilon)\),
whereas
\[
 Q_0-b>(p_0-b)/\gamma+2.
\]
The discount dimensions disappear for a fixed discount. Thus arbitrarily
small perturbations avoid all collisions on the compact piece, an open
condition by compactness. One can take countably many such pieces by
second countability and compact chart exhaustion of the sliced manifolds,
restricting to the closed Lipschitz bound, positive compact discount
intervals, and open invertibility neighborhoods. The pieces need only
cover the target parameters and can include any others where the minor
remains invertible. The Baire intersection proves (W20).

The same proof on a torus works almost surely for independent real Fourier
coefficients with densities, whenever their decay gives a smooth seed
almost surely. On each of the countably many pieces condition on all
coefficients except the finitely many giving the invertible minor. This
probabilistic assertion concerns WX alone.

## W7. What can be intrinsic in the absence of a distinguished seed?

There is a symmetry obstruction even if smooth ambiguity is allowed.
Suppose an assignment to each smooth dynamical system gives a scalar class
\([F_T]\in C^0/C^1\) and commutes with smooth changes of coordinates.
For \(T(x)=b x\) on a torus of dimension \(d\ge2\), \(b\ge2\), that
class must vanish. Indeed the centralizer contains a hyperbolic integral
automorphism \(C\), for instance the companion matrix in W2 for large \(N\).
Thus \(g=F_T-F_T\circ C\) is \(C^1\). On stable increments \(v\) of \(C\)
one has
\[
 F_T(x+v)-F_T(x)
 =\sum_{j\ge0}\{g(C^j(x+v))-g(C^j x)\}.
\]
The remainder tends to zero by uniform continuity, and differentiation
along the stable subspace is justified by summable derivative bounds.
The unstable directions give the same conclusion with a negative sum over
\(j<0\). These complementary directional derivatives are continuous,
so \(F_T\in C^1\). The same argument rules out a canonical nowhere
differentiable representative modulo any smoother error. It works whenever
the centralizer contains such a hyperbolic torus automorphism.

There are, however, two natural objects with no preferred measurement.
Write \(\mathcal Q_r=C^0(X,\mathbb R)/C^r(X,\mathbb R)\), an algebraic
quotient. Define
\[
 \mathcal V_r(T,\lambda)=\ker(I-\lambda T^*:\mathcal Q_r\to\mathcal Q_r),
 \qquad
 \mathcal R_r(T,\lambda)\phi=
 \left[\sum_{j\ge0}\lambda^j\phi\circ T^j\right],\quad \phi\in C^r(X).
 \tag{W22}
\]
The image of \(\mathcal R_r\) is exactly \(\mathcal V_r\), by uniqueness
of the bounded solution to the discount equation. Both objects are
natural under \(C^r\) coordinate changes. One remembers all rough classes.
The other also remembers which probe gives which class.

**Corollary WV.** Let \(T\) be affine on the \(d\)-torus, with
\(\rho(A)>1\) and \(\lambda\rho(A)>1\). For any \(C^d\) map \(S\) and
\(0<\mu<1\),
\[
 \mathcal V_d(T,\lambda)\subseteq\mathcal V_d(S,\mu)
 \quad\Longleftrightarrow\quad
 \mu=\lambda^m,\quad T^N\circ S=T^{N+m}
       \quad\text{for some }m\ge1,\ N\ge0 .
 \tag{W23}
\]
A single seed from Theorem W tests this entire inclusion.

**Proof.** Use the witness from W1 and order \(d\) in (W2).
If \(\Delta(x)\in H_A\) for every \(x\), the chart argument in (W13)
with \(E_{<u}=\ker A^d\) shows \(A^d\Delta\) is locally constant, hence
constant. Some further iterate kills this constant. Conversely the
eventual identity cancels the tails in every defect exactly.

The operator in (W22) admits a much broader rigidity theorem. Its proof
uses no linear model, Fourier basis or generic seed.

**Theorem WI.** Let \(X\) be a compact smooth manifold of positive
dimension without boundary, \(T,S:X\to X\) of class \(C^r\) for an integer
\(r\ge1\), and \(0<\lambda,\mu<1\). Suppose
\(\mathcal R_r(T,\lambda)=\mathcal R_r(S,\mu)\).
For any \(x\) with infinite forward \(T\)-orbit and
\[
 \lambda^n\|DT^n(x)\|^r\longrightarrow\infty ,
 \tag{W24}
\]
one has \(\lambda=\mu\) and \(T^n x=S^n x\) for all sufficiently large
\(n\). In particular a single dense forward orbit satisfying (W24) determines
\(T\) exactly. This applies whenever a full-support ergodic invariant
probability has largest derivative exponent \(\chi\) with
\(\lambda e^{r\chi}>1\), by taking a typical dense orbit.

If (W24) holds uniformly on a dense set of points with infinite orbits,
then
\[
 \mathcal R_r(T,\lambda)=\mathcal R_r(S,\mu)
 \quad\Longleftrightarrow\quad
 \lambda=\mu,\qquad T^n=S^n\quad\text{for all sufficiently large }n .
 \tag{W25}
\]
For surjective \(T\), this forces \(T=S\). The hypothesis in (W25)
holds on the affine torus whenever \(\lambda\rho(A)^r>1\), including
singular \(A\). Indeed the repetition sets \(T^j x=T^k x\), \(j\ne k\),
are proper affine equalities, since distinct powers have distinct spectral
radii. They are nowhere dense. Thus at order **one** already, the natural
operator removes the translation ambiguity for every nonsingular torus
map in the rough range. The remaining ambiguity in the singular case is
real. The maps \((2x,0,0)\) and \((2x,z,0)\) on the three-torus have
identical iterates from their second step onward.

**Proof.** Let \(D\) be the difference of the two discounted sums
before quotienting. Equality of the operators means \(D:C^r\to C^r\)
is everywhere defined. It is bounded by the closed graph theorem, since
both sums are continuous from \(C^r\) to \(C^0\).

We first record how an orbit point can be tested. Fix a nonrepeating
\(T\)-orbit of \(x\), put \(y=T^n x\), \(K=\|DT^n(x)\|>0\), and choose
a unit vector \(v\) attaining \(K\). Take a smooth bump \(\phi_\epsilon\)
supported in the \(\epsilon\)-ball about \(y\), with value
\(\epsilon^r\) at \(y\), sup norm \(\epsilon^r\) and uniformly bounded
\(C^r\) norm. Compactness supplies uniform bump constants. The \(r\)-th
forward difference of \(D\phi_\epsilon\) along the unit geodesic from
\(x\) in direction \(v\), with step \(h=2\epsilon/K\), is bounded by
\(C h^r\). The \(T^n\) term contributes
\((-1)^r\lambda^n\epsilon^r\), since at all the other \(r\) test points
the image is outside the bump for small \(\epsilon\), by differentiability.
Every fixed iterate taking \(x\) elsewhere contributes zero eventually.
After division by \(\epsilon^r\) the series is dominated by the summable
weights times \(2^r\).

In particular, if \(y\) is absent from the entire \(S\)-orbit, then
\(\lambda^n K^r\le C_0\), with a constant independent of \(x,n\).
By (W24) all large \(n\) must instead have
\(T^n x=S^{j_n}x\). The \(S\)-orbit contains infinitely many distinct
points and hence has no repetitions. The matching indices are unique.

For all sufficiently large \(n\) this equality holds on a neighborhood
of \(x\) with the **same** matching index. Indeed choose \(J\ge j_n\)
with \(2^r\sum_{j>J}\mu^j<\lambda^n/4\). If the first \(J+1\) iterates
of \(S\) all miss \(T^n x'\) at a nearby \(x'\), the bump estimate there
still gives
\((3/4)\lambda^n\|DT^n(x')\|^r\le C_0\), provided its \(T\)-orbit does
not repeat at \(T^n x'\). To remove that proviso, truncate the \(T\)-sum
too, after \(N\ge n\) with \(2^r\sum_{j>N}\lambda^j<\lambda^n/4\).
The finitely many other \(T\)-images up to \(N\) remain distinct from
\(T^n x'\) near \(x\), as do all \(S\)-images up to \(J\) except
possibly \(S^{j_n}x'\). A missing match would now give
\(\lambda^n\|DT^n(x')\|^r/2\le C_0\), impossible near \(x\) once
\(\lambda^n K^r>2C_0\). This proves the neighborhood equality.

The matched iterate now gives the identical bump contribution with weight
\(\mu^{j_n}\). Domination on both nonrepeating orbits yields
\[
 |\lambda^n-\mu^{j_n}|\,\|DT^n(x)\|^r\le C_0.
 \tag{W26}
\]
By (W24), \(j_n-n\log\lambda/\log\mu\to0\). Consecutive differences
are integers, so \(\log\lambda/\log\mu=m\) is a positive integer and
\(j_n=mn\) eventually. If \(m>1\), all sufficiently late \(S^{mn-1}x\)
are absent from the \(T\)-orbit. The late \(T\)-points have their own
distinct matches and only finitely many earlier points remain.
Yet the neighborhood equality gives
\[
 \|DT^n(x)\|=\|DS^{mn}(x)\|
       \le\|DS\|_\infty\|DS^{mn-1}(x)\|.
\]
Thus \(\mu^{mn-1}\|DS^{mn-1}(x)\|^r\to\infty\), contradicting the
missing-point estimate with roles reversed. Hence \(m=1\) and
\(\lambda=\mu\).

For a dense orbit the equal tail forces \(T=S\) by continuity. Under
uniform growth the thresholds for a match, neighborhood equality and
(W26) are independent of \(x\) on the dense set. Once the discount is
known, (W26) forces \(j_n=n\) uniformly by the gap to the adjacent powers.
Continuity extends equality of all sufficiently late iterates to \(X\).
The converse of (W25) follows by subtracting finite prefixes. For
surjective \(T\), two consecutive equalities cancel on the right to
give \(T=S\). This proves WI.

There is also a useful version for sporadic large derivatives. If the
left side of (W24) is merely unbounded along one infinite orbit, then
\(\lambda=\mu\) and \(T^n=S^n\) on a neighborhood of \(x\) for every
\(n\) at which that quantity exceeds a fixed constant. Indeed the peaks
still supply infinitely many distinct matches, so both orbits are
nonrepeating. Along a subsequence of diverging peaks the immediately
preceding quantities diverge too, by the bound on \(DT\). Applying
(W26) to those consecutive pairs again gives the integer \(m\) and
\(j_n=mn\) at large peaks. If \(m>1\) the large derivative at
\(S^{mn-1}\) forces a reverse match with relative weight tending to 1,
impossible because its exponent \(mn-1\) stays a full integer away from
every multiple of \(m\). With \(m=1\), (W26) and the gap between adjacent
powers give the asserted neighborhood equalities.

The distinction between (W23) and (W25) concerns what is retained from
the same exact experiment. The space of rough classes can lose an initial
translation. The operator retaining the response to each input can detect
it without any absolute output values. Both objects vanish on zero-entropy
affine torus maps by polynomial derivative growth.

## W8. The sharp analytic threshold, including equality

Define the maximal derivative growth factor
\[
 G(T)=\lim_{n\to\infty}\|DT^n\|_\infty^{1/n}.
\]
The limit exists by submultiplicativity, with zero allowed. It is
invariant under \(C^1\) conjugacy, since the two derivative norms then
differ by bounded factors independent of \(n\).

**Theorem WA.** On a connected compact real analytic manifold of positive
dimension without boundary, let \(T\) be a real analytic self-map. For
every integer \(r\ge1\) and \(0<\lambda<1\),
\[
 \mathcal R_r(T,\lambda)=0
 \quad\Longleftrightarrow\quad
 \lambda G(T)^r<1 .
 \tag{W27}
\]
If \(\lambda G(T)^r\ge1\), then for **every** real analytic competitor
\(S\) and any \(0<\mu<1\),
\[
 \mathcal R_r(T,\lambda)=\mathcal R_r(S,\mu)
 \quad\Longleftrightarrow\quad
 \lambda=\mu,\qquad T^n=S^n\quad\text{for all sufficiently large } n .
 \tag{W28}
\]
Real analyticity is used only to ensure that two distinct iterates under
comparison cannot agree on an open set. The same conclusions hold for
\(C^r\) maps whose collection of powers has this property.

For surjective \(T\), eventual equality implies equality of maps. In
particular, choosing \(r=1\) and the intrinsic discount \(G(T)^{-1/2}\)
when \(G(T)>1\) gives an exact operator invariant of analytic surjections
up to analytic coordinate change, even if the discount is concealed.
Every positive-entropy analytic map satisfies \(G(T)>1\). Indeed on a
\(d\)-manifold, an \(L\)-Lipschitz self-map has topological entropy at
most \(d\log\max(1,L)\) by covering with balls of radius proportional to
\(\max(1,L)^{-n}\). Apply this to each power of \(T\) and divide by the
power. Conversely positive maximal growth can also come from a repelling
orbit in a zero-entropy system. An orientation-preserving circle
diffeomorphism \(x\mapsto x+c\sin(2\pi x)\), \(0<c<1/(2\pi)\), is one
example. A circularly ordered separated set has at most \(n/\epsilon\)
points apart from the singleton case, since each adjacent arc must reach
length \(\epsilon\) during the \(n\) iterates and the arcs remain ordered.

**Proof of subcritical vanishing.** If \(\lambda G(T)^r<1\), choose \(N\)
so that
\(\lambda^N\max(1,\|DT^N\|_\infty^r)<1\).
On the vector of sup norms of covariant derivatives of orders \(0,\ldots,r\),
pullback by \(T^N\) is bounded componentwise by a lower triangular matrix
with diagonal \(1,L,\ldots,L^r\), \(L=\|DT^N\|_\infty\). The highest
derivative of the outer function is contracted only against copies of
\(DT^N\) in the chain rule. All other terms involve lower derivatives
with bounded coefficients. Multiplication of the matrix by \(\lambda^N\)
makes its spectral radius less than one. Grouping the discounted series
in residue classes modulo \(N\) now gives convergence in \(C^r\).

**A summability test.** Suppose
\[
 \sum_{n\ge0}\lambda^n\|DT^n(x)v\|^r\le C\|v\|^r
 \qquad\text{for every }x,v .
 \tag{W29}
\]
Write \(F_x(v)\) for the sum. It lies between \(\|v\|^r\) and
\(C\|v\|^r\), and
\[
 F_{Tx}(\lambda^{1/r}DT(x)v)
 =F_x(v)-\|v\|^r\le(1-1/C)F_x(v).
\]
Iteration gives \(\lambda G(T)^r\le1-1/C<1\). This strict conclusion
detects the critical equality case.

**Simultaneous bumps.** Assume henceforth \(\lambda G(T)^r\ge1\).
The powers of \(T\) are pairwise distinct as maps, since eventual
periodicity would imply \(G(T)\le1\). First suppose that
\(\mathcal R_r(T,\lambda)=0\). Then its unquotiented sum is a bounded
operator \(C^r\to C^r\) by the same closed graph argument as in WI.
Consider also, for the comparison case, a second map \(S\) with distinct
powers and equal rough operator. In that case the bounded operator used
below is the difference of the two sums.

There is a dense set of points \(x\) at which all powers under consideration,
including the identity, agree only when they are identical as maps. This
follows by removing the countably many closed nowhere dense coincidence
sets of distinct powers. For each \(n\ge1\) let \(c_n=\lambda^n\) if
there is no matching positive power of \(S\), including the one-system
case. If \(T^n=S^j\), write \(c_n=\lambda^n-\mu^j\). The match is unique.
For every finite set \(I\) of positive integers, every such \(x\), and
every unit tangent \(v\), one has
\[
 \sum_{n\in I}|c_n|\,\|DT^n(x)v\|^r\le C_1
 \tag{W30}
\]
with \(C_1\) independent of \(I,x,v\).

To verify (W30), discard the zero terms and set
\(b_n=\|DT^n(x)v\|>0\). Use a common geodesic step \(h\) and add bumps
centered at the distinct \(T^n x\), \(n\in I\), of radii \(h b_n/2\)
and signed heights \(\operatorname{sgn}(c_n)(h b_n/2)^r\). For small
\(h>0\) their supports are disjoint, so the sum has uniformly bounded
\(C^r\) norm, independently of how many were selected. As in WI, the
\(r\)-th difference divided by \(h^r\) receives from each selected time
the contribution \((-1)^r2^{-r}|c_n| b_n^r\). A matching iterate gives
exactly the same evaluation because it agrees as a map. Each fixed
unselected iterate eventually misses the bumps. The limit as \(h\to0\)
passes through both series by geometric domination with the finite factor
\(\max_{n\in I} b_n^r\). The operator bound proves (W30), which extends
to every point \(x\) by continuity for each fixed \(I\).

In the one-system case (W30) yields (W29) after inserting the zeroth
term. This contradicts the summability test and proves (W27). For an equal
operator the second system must therefore have \(\mu G(S)^r\ge1\) too.
In particular its powers are pairwise distinct as required above.

**Matching the time scales.** If there were no positive matched powers,
(W30) would again imply (W29). Every pair \(T^n=S^j\) satisfies
\(G(T)^n=G(S)^j\) by taking further powers. Thus \(j/n\) is one fixed
positive rational number \(a/b\) in lowest terms. If \(b>1\), every
positive \(n\) outside \(b\mathbb N\) is unmatched. Their terms in
(W29) have bounded sum by (W30), while each missing multiple \(n\) is
controlled by its predecessor through
\[
 \lambda^n\|DT^n(x)v\|^r
 \le\lambda\|DT\|_\infty^r
       \lambda^{n-1}\|DT^{n-1}(x)v\|^r .
\]
This would imply (W29). Hence \(b=1\). Reversing the roles forces
\(a=1\), so all matches occur at the same time. If the discounts differed,
\(|\lambda^n-\mu^n|\ge c\lambda^n\) for a fixed \(c>0\) and \(n\ge1\),
again impossible.

Finally \(\{n\ge1:T^n=S^n\}\) is closed under addition. Its gcd must be
one by the same predecessor estimate. It is then cofinite. Indeed choose
finitely many members with gcd one and one of them \(m\). The additive
semigroup they generate hits every residue modulo \(m\), since a submonoid
of a finite group is a subgroup. Adding multiples of \(m\) finishes the
argument. Finite-prefix cancellation proves the converse of (W28).

The simultaneous-bump argument also shows that in the active regime
\(\lambda G(T)^r\ge1\) a residual set of \(C^r\) seeds has output outside
\(C^{r-1,1}\), where the last derivative is required to be Lipschitz.
Otherwise the family of normalized geodesic \(r\)-th differences as
linear functionals of the seed would be uniformly bounded on a nonmeager
set. Its pointwise boundedness set is a union of closed sets, so one
would contain a ball and imply a uniform operator bound by subtraction.
That bound alone suffices for the one-system proof of (W30).

## W9. A sharp forward exponent without analyticity

**Theorem WH.** Let \(T\) be any \(C^2\) self-map of a connected compact
smooth manifold without boundary. Suppose \(G=G(T)>1\). Take \(0<\alpha<1\)
and \(\lambda=G^{-\alpha}\). For a residual set of real \(C^1\) seeds the
global Hölder exponent of \(W\), defined as the supremum of the orders
\(\gamma\in(0,1]\) with \(W\in C^{0,\gamma}\), is exactly \(\alpha\).
The theorem makes no assertion of pointwise roughness everywhere or of
membership at the exact exponent.

**Proof.** For each \(B>G\), \(\|DT^n\|_\infty\le C_B B^n\).
Using \(\min(1,B^n t)\le (B^n t)^\gamma\) gives the upper regularity
bound for any \(\gamma<\alpha\) by taking \(B\) sufficiently close to \(G\).
For \(\alpha<\gamma\le1\) we exhibit functionals
\[
 \phi\longmapsto\frac{W(x)-W(x')}{d(x,x')^\gamma}
\]
with unbounded norms on \(C^1\). The same closed-set argument as in W8
then shows that \(W\) fails to be \(\gamma\)-Hölder on a residual set.
Take a countable sequence \(\gamma\downarrow\alpha\).

The second derivative satisfies \(\|\nabla DT^n\|_\infty\le C'_B B^{2n}\).
Indeed the iterated second-order chain rule bounds it by
\[
 \|\nabla DT\|_\infty
 \sum_{j=0}^{n-1}\|DT^{n-1-j}\|_\infty\,\|DT^j\|_\infty^2 .
\]
Choose \(x_n,v_n\) realizing \(\|DT^n(x_n)v_n\|\ge G^n\) for a unit
vector, possible by submultiplicativity. A unit geodesic from \(x_n\)
of length \(t_n=cG^n B^{-2n}\), with \(c>0\) sufficiently small, has
image under \(T^n\) reaching distance at least
\[
 u_n=c_1 G^{2n} B^{-2n}
\]
from \(T^n x_n\). To see this, the image length is at most
\(C_B B^n t_n\), so it stays in a uniformly controlled normal chart.
Its second coordinate derivative is bounded by \(C''_B B^{2n}\).
Taylor's estimate leaves at least half the initial speed times \(t_n\)
in the starting tangent direction.

Let \(E_n=\{T^j x_n:0\le j\le2n\}\). Along the image arc the distances
from \(T^n x_n\) fill the interval \([0,u_n]\). The distances from that
center of the at most \(2n+1\) points of \(E_n\) leave some value at
distance at least \(a_n=u_n/(8n+8)\) from all of them. By the reverse
triangle inequality there is thus \(x'_n\) on the original geodesic with
\(d(T^n x'_n,E_n)\ge a_n\).

Use the seed \(-\min(a_n,d(\,\cdot\,,E_n))\). It vanishes on the first
\(2n+1\) orbit points from \(x_n\) and is nonpositive everywhere. The
term \(n\) in \(W(x_n)-W(x'_n)\) contributes \(\lambda^n a_n\) and all
the other terms through \(2n\) have the same weak sign. The adverse tail
is at most \(a_n\lambda^{2n+1}/(1-\lambda)\). Approximate this Lipschitz
seed uniformly to \(o(\lambda^n a_n)\) by smooth functions of bounded
\(C^1\) norm, using convolution in finitely many charts and a partition
of unity. The resolvent has uniform norm at most \(1/(1-\lambda)\) on
\(C^0\), so the lower bound survives. The resulting quotient is at least
a constant times
\[
 \frac{\lambda^n a_n}{t_n^\gamma}
 \asymp \frac{1}{n}
 \left[\lambda G^\gamma(G/B)^{2(1-\gamma)}\right]^n .
\]
The bracket exceeds one for \(B>G\) sufficiently close to \(G\), proving
the claim.

Together WA and WH give a two-way statement without choosing a marked
coordinate or a specially designed probe. On analytic surjections with
\(G>1\), at \(\lambda=G^{-1/2}\) the full response modulo \(C^1\)
determines the map, and a generic probe in its \(C^1\) domain gives
global exponent \(1/2\). The numerical exponent here is fixed by the
chosen discount rule. The growth mechanism forcing exact regularity,
and the recovery of the map after discarding the smooth parts, are the
conclusions. On affine tori W1 supplies the stronger everywhere statement.

## W10. Scope and comparison

The dynamical system does not single out a preferred scalar function.
For any smooth \(g\), taking \(\phi=g-\lambda g\circ T\) produces
\(W=g\), even on a positive-entropy torus. A probe depending only on
the first coordinate of \((x,y)\mapsto(2x,y+a)\) ignores the rotation
entirely. The cosine seed on the circle gives a rough even \(W\) for
\(T(x)=bx\), \(b\ge2\), \(\lambda b>1\), and then \(S(x)=-bx\) also
passes the same defect test. The fundamental and phase-shifted harmonics
in W3 remove this sign ambiguity. Baire genericity means that one can fix
the experiment independently of the map. It is no claim that every seed,
or a unique seed extracted from bare chaos, works.

Theorem W gives intrinsic information in the equivalence class of the
**result** modulo smooth functions on a smooth domain. The calibrated
theorem WX uses a known common measurement and known starting sites. It
applies even to smooth sums and gives no bound on noise tolerance. Neither
test can be inferred from the value distribution alone. For example Haar
measure forgets precomposition by any volume-preserving change of variables.
In a DCET comparison these are invariants only when the corresponding
observation structure is shared. Equality of a stationary mark process
alone supplies no family of individually initialized torus points.

Discounted orbit sums and invariant rough graphs have a long history.
[Kaplan, Mallet-Paret and Yorke](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/lyapunov-dimension-of-a-nowhere-differentiable-attracting-torus/97D75CD2E163BEF02B0E4A1F59D22FB5)
study the fractal dimension of invariant tori. For a linear expanding
circle map and analytic seed, [Ren and Shen](https://arxiv.org/abs/2007.04312)
give an analytic versus exact Hausdorff-dimension dichotomy.
[Johnsen](https://arxiv.org/abs/1610.06354) uses Fourier localization for
nowhere differentiability. [Todorov](https://arxiv.org/abs/1507.08938)
and [de Lima and Smania](https://arxiv.org/abs/1508.02033) analyze regularity
in related twisted cohomological equations.

The finite-sample proof shares the analytic incidence idea of
[Sontag](https://doi.org/10.1007/s00332-002-0506-0) and the
[finite witness theorem of Amir and coauthors](https://arxiv.org/abs/2306.06529),
and the dimension-versus-Hölder argument of generic projection theory,
as in [Hunt and Kaloshin](https://doi.org/10.1088/0951-7715/12/5/303).
The key extra step here is obtaining independent signed orbit measures
from one common observable after slicing the bad finite-iterate coincidences.
Only the individual powers must be analytic. The rough inverse W instead
classifies all competing smooth maps through the exact spectral threshold
in (W2). A targeted literature search did not locate these two statements
in this form. This is a research draft, with no claim of established priority.
