# What one discounted function reveals about the expansion spectrum

Let \(T:X\to X\) have background metric \(d_0\), and put
\[
 \lambda=e^{-a},\qquad a>0,\qquad
 d_a(x,y)=\sup_{n\ge0}\lambda^n d_0(T^n x,T^n y),\qquad
 W_\phi(x)=\sum_{n\ge0}\lambda^n\phi(T^n x).
\]
The time step stays fixed. Measure a graph in the ordinary product metric,
equivalently by \(d_F(x,y)=\max\{d_0(x,y),|F(x)-F(y)|\}\) on its domain.

For affine torus maps, varying \(a\) in the dimension of \(d_a\)
reveals all strictly expanding eigenvalue moduli. Even at **one fixed**
\(a\), finitely many projected graphs formed from translates of a single
real discounted function recover the moduli above \(e^a\). On nonlinear
conformal coverings, a projection law detects pressure even when the
dimension of \(d_a\) only records degree and base dimension. The full
response operator in [the resolvent chapter](weierstrass.md) has a separate
reconstruction theorem.

## D1. Affine orbit balls and the critical logarithm

Let \(X=\mathbb T^d\) have its flat metric and
\(T x=Ax+b\), \(A\in M_d(\mathbb Z)\). Write
\[
 \chi_i=\log|\eta_i|,\quad p_i=\max(1,\chi_i/a),\quad
 p_1\ge\cdots\ge p_d,\qquad D=\sum_i p_i ,
\]
where the \(\eta_i\) are the complex eigenvalues with algebraic
multiplicity, and \(\log0=-\infty\). Let
\(\kappa=\sum_J\binom{\ell_J}{2}\) over complex Jordan blocks of sizes
\(\ell_J\) at modulus \(e^a\), counting a conjugate pair twice. Put
\(L(t)=1+|\log t|\) for small \(t>0\).

**Theorem D.** Haar probability \(v\) satisfies uniformly in \(x\)
\[
 v(B_{d_a}(x,t))\asymp t^D L(t)^{-\kappa}.
 \tag{D1}
\]
The Hausdorff measure of the torus for this gauge is positive and finite.
The Hausdorff dimension and both box dimensions are \(D\), and the
covering number is \(\asymp t^{-D}L(t)^\kappa\). The dimension profile gives
\[
 a(D(a)-d)=\sum_i(\chi_i-a)_+ .
 \tag{D2}
\]
The negative right derivative counts the exponents strictly above \(a\).
The limit of the right side as \(a\downarrow0\) is the topological entropy.
For example \(2I_2\) and the size-two Jordan block at 2 have identical
dimension profiles but distinct covering orders at \(a=\log2\).

**Proof.** The metric is translation invariant, independent of \(b\).
Choose a small \(\delta>0\) with \((1+\|A\|)\delta<1/2\). Set
\(N=\lfloor\log(\delta/t)/a\rfloor\). For a point in the ball at zero,
the small lifts through time \(N\) satisfy \(v_{j+1}=Av_j\) because the
possible lattice discrepancy has norm less than one. Thus the ball is
contained, in lift coordinates, in
\[
 t C_N,\qquad
 C_N=\{z:|(\lambda A)^jz|\le1,\ 0\le j\le N\}.
\]
Conversely \(tC_{N+c}\) projects inside the closed ball for a fixed \(c\)
large enough that \(\lambda^{N+c}\operatorname{diam}(X)\le t\).
Changing \(t\) by a constant factor absorbs open versus closed balls.

In a fixed Jordan splitting for \(\lambda A\), these conditions decouple
up to constants. On the strictly contracting space a fixed ball suffices
and is necessary up to constants. On the expanding space the last
condition controls all previous ones, by bounded inverse powers. Its
volume factor is \(\exp(-N\sum_i(\chi_i-a)_+)\).
On a critical block of size \(\ell\), index coordinates from the
eigenvector end. The conditions are equivalent up to constants to
\[
 |z_j|\le (1+N)^{-(j-1)},\qquad 1\le j\le\ell .
\]
Sufficiency follows from the binomial expansion. For necessity remove the
unit phase from the first coordinate of the powers. The result is a
polynomial in time with coefficients in the binomial basis equal to the
\(z_j\) up to unit factors. Evaluate at \(\ell\) integers with distinct
limiting ratios to \(N\). The matrix on \(N^{j-1}z_j\) tends to an
invertible Vandermonde matrix with factorial column factors. This proves
the claim for large \(N\), and finitely many small \(N\) only affect
constants. Multiplying the volume factors gives (D1). The covering and
Hausdorff assertions follow by disjoint-ball packing and the mass bound.

In real coordinates adapted to the spectral splitting, there is a
\(K<\infty\) such that, for all small \(t\),
\[
 \prod_i[-c t^{p_i}L(t)^{-K},c t^{p_i}L(t)^{-K}]
 \ \subseteq\ B_{d_a}(0,t)\
 \subseteq\
 \prod_i[-C t^{p_i}L(t)^K,C t^{p_i}L(t)^K].
 \tag{D3}
\]
Indeed powers and inverse powers on any expanding block have the
exponential factors prescribed by its modulus times at most a fixed
polynomial in \(N\). This includes nonnormal and singular matrices.

## D2. Finite translates of one scalar function

For \(q\) a positive integer let \(H_q=q^{-1}\mathbb Z^d/\mathbb Z^d\)
and set
\[
 F_q(x)=\big(W_\phi(x+\tau)\big)_{\tau\in H_q}.
\]
Every component is read from the same scalar function. One does need the
translation structure of the torus.

**Theorem DT.** There is a residual set of real scalar seeds in \(C^1\)
for which, for every affine torus map and every \(a>0\), some finite
grid gives
\[
 c\,d_a(x,y)L(d_a(x,y))^{-K}
 \ \le\ d_{F_q}(x,y)\
 \le C\,d_a(x,y)L(d_a(x,y))^K
 \tag{D4}
\]
at small distances. If no eigenvalue has modulus \(e^a\), one can take
\(K=0\). The same genericity statement holds separately in \(C^\infty\)
and in each real analytic Fourier Banach space in Theorem W. The seed can
be chosen independently of \(A,b,a\). The grid and comparison constants
can depend on \(A,a,\phi\). Every sufficiently large prime \(q\) works.

**Proof, orbit estimates.** Use the real spectral splitting
\(E_f\oplus E_s\) according to \(|\eta|>e^a\) and \(|\eta|\le e^a\).
In \(E_f\), take an equivalent norm in which \(A\) expands by a factor
\(u>e^a\) in every direction, possible by scaling Jordan chains.
On a small fast displacement \(w\ne0\), let \(n\) be the first time
\(\|A^n w\|\ge\delta_0\), for a sufficiently small fixed \(\delta_0\).
Then \(\delta_0\le\|A^n w\|\le C\delta_0\), this lift is unambiguous,
and
\[
 d_a(0,w)\asymp\lambda^n,\qquad
 \sum_{j\ge0}\lambda^j d_0(0,A^j w)\le C\lambda^n .
 \tag{D5}
\]
Before \(n\), the summands are at most
\(C\delta_0\lambda^n(\lambda u)^{-(n-j)}\).
After \(n\) use the diameter. In particular (D5) bounds differences
of any translated \(W_\phi\) on a fast displacement by
\(C\|\phi\|_{C^1}\lambda^n\).

For a small \(w\in E_s\) the same sum is at most
\(C|w|L(|w|)^{K_0}\), with \(K_0=0\) if no critical block occurs.
Indeed the powers of \(\lambda A\) on this subspace decay exponentially
in the strictly contracting case, and otherwise grow at most polynomially.
Sum through \(\lceil|\log |w||/a\rceil\), then use the diameter.
For arbitrary small \(w=w_f+w_s\), both components have Euclidean size
at most \(C|w|\), and \(d_a(0,w)\ge d_0(0,w)\). If
\(\|F_q(x+w_f)-F_q(x)\|\ge c d_a(0,w_f)\), the triangle inequality gives
\[
 d_a(0,w)\le C\big(\|F_q(x+w)-F_q(x)\|
                      +|w|L(|w|)^{K_0}\big).
\]
When \(|w|<d_a(0,w)^2\) the second term is negligible, and otherwise
\(L(|w|)\le2L(d_a(0,w))\). This proves the lower bound in (D4) given
the fast displacement estimate. The upper bound follows from (D5) and
the same decomposition. If \(E_f=0\), this already proves (D4).

**Proof, isolating an iterate.** Suppose \(E_f\ne0\). Start with any
real trigonometric polynomial \(P\). Choose linearly independent integer
frequencies \(k_1,\ldots,k_d\) with nonzero leading top projection for
\(B=A^{\mathsf T}\), satisfying for every frequency \(l\) of \(P\) or
among the added signed frequencies \(\pm k_i\)
\[
 B^u k_i=B^v l,\qquad u,v\ge0
 \quad\Longrightarrow\quad u=v,\quad l=k_i .
 \tag{D6}
\]
For construction use (W4) in [W3](weierstrass.md). With \(\rho=\rho(A)\),
the leading projection satisfies \(LB=\rho UL\), \(U\) an isometry.
Take \(d\) linearly independent lattice vectors outside \(\ker L\).
Multiply each by a positive integer so that its projected length avoids
the previous lengths and the nonzero projected lengths of \(P\) modulo
\(\rho^{\mathbb Z}\). At each step there are only \(O(\log H)\) excluded
integers up to \(H\). Equality of projected lengths then forces the same
unsigned frequency and equal times. The opposite sign is impossible
because the projection never vanishes.

Set
\[
 P_*(x)=P(x)+2\varepsilon\sum_i\cos(2\pi k_i\cdot x),\qquad
 \varepsilon>0 .
\]
Take \(\delta_0\) in (D5) small enough that the phases
\(k_i\cdot A^n w\) are within \((-1/4,1/4)\). Since the \(k_i\) span,
some \(i\) satisfies
\[
 |e(k_i\cdot A^n w)-1|\ge c_0\delta_0,\qquad
 e(t)=\exp(2\pi i t).
 \tag{D7}
\]
For the difference of the grid vectors, apply the normalized discrete
Fourier coefficient at \(B^n k_i\bmod q\). Its norm as a functional for
the maximum norm is at most one. The observation at time \(j\) and
frequency \(l\) contributes only when \(B^j l=B^n k_i\bmod q\), since
\(T^j(x+\tau)=T^j x+A^j\tau\).

For any fixed integer \(M\), all sufficiently large primes \(q\) exclude
every such collision with \(|j-n|\le M\) except \(j=n,l=k_i\). Indeed if
\(n\ge j\), the congruence implies
\[
 B^d(B^{n-j} k_i-l)=0\bmod q ,
\]
since over any field the kernels of powers of a \(d\)-by-\(d\) matrix
stabilize by power \(d\). For \(j\ge n\) interchange the two terms. The
finitely many resulting integer vectors are nonzero by (D6), apart from
the intended term. No sufficiently large prime annihilates any of them.
This step works also for singular \(A\).

The isolated contribution has modulus at least
\(c_0\varepsilon\delta_0\lambda^n\) by (D7). The other times combined
contribute at most
\[
 C_{P_*}\lambda^n
   \left((\lambda u)^{-M}+\lambda^M\right)
\]
by the two tail estimates of (D5). Choose \(M\) sufficiently large.
This lower bound persists in a \(C^1\) neighborhood of \(P_*\), by (D5)
and the norm of the discrete Fourier coefficient. The neighborhood is
independent of \(b\) and of all sufficiently large primes.

Finally work uniformly on compact subintervals on which the fast splitting
is fixed and separated from the threshold, and separately at each
critical value. The constants in the fast estimates are uniform there.
For each such compact set the neighborhoods just constructed have dense
union, by taking \(P\) arbitrary and \(\varepsilon\) arbitrarily small.
They are open in each indicated function space and polynomials are dense
in each. A countable exhaustion and the countably many integral matrices
give the assertion by Baire's theorem.

## D3. Recovering all fast exponents from finitely many dimensions

**Theorem DP.** Fix a function and grid satisfying (D4). For Lebesgue
almost every real \(m\)-by-\(q^d\) matrix \(P\), the graph of \(PF_q\)
has equal Hausdorff and box dimensions
\[
 D_m=\min_{0\le\beta\le1}
 \left\{\sum_{i=1}^d\max(1,\beta p_i)+m(1-\beta)\right\}.
 \tag{D8}
\]
All matrices satisfy the upper bound. In particular, a single real
linear combination of the translates has graph dimension
\(d+1-1/p_1\) for almost every choice of coefficients. The formula
concerns a linear combination of spatial translates. It need not hold
for an arbitrary one of the individual functions.
The exceptional set may depend on the system, discount and seed.

**Upper bound.** Cover the torus at ordinary resolution \(r\), additionally
restricting each set to have \(d_a\)-diameter at most \(r^\beta\).
For \(0<\beta\le1\), the inner rectangle in (D3) permits this with
\[
 C L(r)^{K'} \prod_i\max(r^{-1},r^{-\beta p_i})
\]
sets. The vertical diameter on each is at most
\(C r^\beta L(r)^K\), so the extra covering cost is at most
\(C L(r)^{Km}r^{-m(1-\beta)}\). For \(\beta=0\) use the ambient bound.
This proves the upper estimate even for the upper box dimension.

**Lower bound.** Take independent standard Gaussian entries of \(P\).
The resulting law has a strictly positive density. For a fixed pair put
\(t=d_a(x,y)\), \(\Delta F=F_q(x)-F_q(y)\). The probability of graph
distance at most \(r\) vanishes unless \(d_0(x,y)\le r\), and otherwise
is bounded by
\[
 \min(1,C_m(r/|\Delta F|)^m).
\]
For \(t\ge r\) this is bounded by \(C L(r)^{K'}(r/t)^m\).
Indeed (D4) bounds \(\max(d_0,|\Delta F|)\) from below. If \(d_0\)
already accounts for the lower bound, increase the constant to make
the claimed estimate at least one. Large constant scales cause no issue
since \(d_a\to0\) uniformly as \(d_0\to0\).
For \(r\le t\ll1\), (D3) gives
\[
 v\{y:d_0(x,y)\le r,\ d_a(x,y)\le t\}
 \le C L(r)^{K'}\prod_i \min(r,t^{p_i}).
\]
Sum over the dyadic shells \(t/2<d_a(x,y)\le t\) from \(r\) to a fixed
scale, and use the last estimate alone for \(d_a\le r\).
Writing \(t=r^\beta\), each contribution is at most
\(C L(r)^{K'} r^{D_m}\) by (D8). Thus the expected mass of pairs within
graph distance \(r\), for the pushforward of Haar probability, is
\(O(L(r)^{K'+1}r^{D_m})\). Summation over dyadic radii gives finite expected
\(s\)-energy for every \(s<D_m\). Almost surely the graph has Hausdorff
dimension at least \(D_m\) by the energy criterion.

**Inverse rule.** Set \(D_0=d,\ C_j=\sum_{i\le j}p_i,\ C_0=0\), and
let \(k\) be the number of \(p_i>1\). Extend the right side of (D8) to
real \(m\ge0\). On \(C_{j-1}\le m\le C_j\), \(1\le j\le k\), a
minimizer is \(\beta=1/p_j\), by the left and right slopes in \(\beta\).
Consequently
\[
 D_m=d+\sum_{i<j}(p_i-1)
          +(m-C_{j-1})(1-1/p_j).
 \tag{D9}
\]
For \(m\ge C_k\) it is constant at \(D\). Repeated \(p_i\)'s give adjacent
segments with equal slope.

Read successively the integer samples
\(m_j=\lfloor C_{j-1}\rfloor+1\). This is strictly past \(C_{j-1}\)
and at most one unit later, inside the next segment whenever \(p_j>1\).
Its slope from the known left endpoint therefore gives \(p_j\) by (D9).
A zero slope means all remaining \(p_i=1\). Stop also upon finding all
\(d\) values. One may take successive initial rows of the same generic
matrix, since the exceptional sets are null for each integer row count.
Thus finitely many graph dimensions at a single discount determine
every \(\chi_i>a\), including multiplicities. The largest required
row count is at most \(\lceil D\rceil\). This is exact identifiability,
without a finite-precision claim or a uniform bound on the number of
translations over unbounded matrices.

There is a definition from \(W_\phi\) alone which avoids knowing a good
grid. Take the supremum of graph dimensions over all finite sets of
translations and all real matrices with \(m\) rows. This gives exactly
\(D_m\) for the seeds of DT, attained by some finite observation. Indeed
for *any* Lipschitz seed, on any compact system,
\[
 |W_\phi(x)-W_\phi(y)|\le C\,d_a(x,y)L(d_a(x,y)).
 \tag{D10}
\]
Sum the first \(O(L(d_a))\) terms using the definition of \(d_a\), and
bound the geometric tail by \(C d_a\). Translation invariance of \(d_a\)
in the affine case supplies the upper bound of DP for every finite set
of translations. DT and DP provide attainment.

There is a second interpretation of each projected output. The matrices
\(A^j\bmod q\) are eventually periodic, say with starting index \(J\)
and period \(M\). A scalar combination \(Y=\sum_\tau c_\tau W_\phi(\,\cdot+\tau)\)
is, up to a finite prefix of the same regularity as \(\phi\), exactly
\[
 Y(x)-Y_{\rm prefix}(x)
 =\sum_{\ell\ge0}\lambda^{M\ell}\Psi(T^{M\ell}x),\qquad
 \Psi(x)=\sum_{j=J}^{J+M-1}\lambda^j
              \sum_{\tau\in H_q}c_\tau\phi(T^j x+A^j\tau).
\]
Thus even the one-output law yields examples of ordinary real scalar
resolvents with an exact Hausdorff dimension, for a fixed iterate of
the original map. The prefix is Lipschitz and preserves graph dimensions.
The normalized exponents \(p_i\) are unchanged when both the time step
and the logarithmic discount are multiplied by \(M\).

**Four-dimensional separation.** At \(a=\log2\) compare
\[
 A=\operatorname{diag}(16,8,2,2),\qquad
 A'=\operatorname{diag}(16,4,4,2).
\]
They have the same maximal growth 16, entropy \(9\log 2\), unprojected
dimension \(D=9\), and one-output dimension \(D_1=19/4\). Yet
\(D_5=7+2/3\) for the first and \(7+1/2\) for the second. The fifth
output distinguishes how expansion is distributed between coordinates.
By contrast, replacing any subthreshold modulus by another subthreshold
modulus has no effect on (D8).

## D4. Conformal coverings and the critical variation of the Jacobian

Let \(X\) be a connected compact Riemannian manifold of dimension \(d\)
without boundary. Suppose \(T\) is \(C^{1+\epsilon}\) and conformal with
\[
 \psi(x)=\log\|DT_x\|\ge c>0,\qquad
 S_n\psi=\sum_{j=0}^{n-1}\psi\circ T^j,\qquad
 J_n=|\det DT^n|=e^{d S_n\psi}.
\]
This is a covering of degree \(b\) in the sense of number of preimages.
Write \(h=\log b,\ p(s)=P_T(-s\psi)\) and normalize Riemannian volume
\(v(X)=1\).

**Theorem DC.** For every \(a>0\),
\[
 \dim_H(X,d_a)=\dim_B(X,d_a)=D_*:=\max(d,h/a).
 \tag{D11}
\]
The covering number at radius \(t\) is \(\asymp t^{-D_*}\) and
\(0<\mathcal H^{D_*}_{d_a}(X)<\infty\), except in the following case.
If \(ad=h\) and \(J_1/b\) is not a continuous multiplicative coboundary,
then
\[
 N_{d_a}(t)\asymp t^{-d}L(t),\qquad \mathcal H^d_{d_a}(X)=\infty .
 \tag{D12}
\]
The coboundary condition means \(J_1(x)/b=u(x)/u(Tx)\) for continuous
strictly positive \(u\).

**Background facts.** Every small ball eventually maps onto \(X\).
Lift paths from \(T^n x\) to arbitrary endpoints by the covering \(T^n\).
Their lengths on lifting are at most \(e^{-nc}\) times their original
lengths, which can be bounded by the diameter. Thus \(T\) is
topologically exact. We use the standard
[transfer and Gibbs theorems for expanding maps](https://doi.org/10.1017/CBO9781316422601.013)
with Hölder potential \(-s\psi\). The operator
\[
 \mathcal L_s f(y)=\sum_{Tx=y}e^{-s\psi(x)} f(x)
\]
has positive eigenfunction and full-support eigenmeasure at \(e^{p(s)}\),
and \(\mathcal L_s^n1\asymp e^{np(s)}\) uniformly. The corresponding
ergodic Gibbs probability \(\nu_s\) gives a sufficiently small fixed-radius
length-\(n\) Bowen ball at \(x\) mass comparable to
\(e^{-np(s)-sS_n\psi(x)}\). Its metric entropy is
\(H_s=p(s)+s\chi_s\), where \(\chi_s=\int\psi\,d\nu_s\).
In particular \(p(0)=h=h_{\rm top}(T)\) and \(p(d)=0\), the latter by
change of variables against \(v\). The pressure decreases strictly since
\(\psi\ge c\). The variational principle at \(d\) gives
\(H_s\le d\chi_s\).

**Local geometry.** On a small inverse branch of \(T^n\) based at \(x\),
lengths are distorted by factors comparable to \(e^{-S_n\psi(x)}\).
Indeed inverse branches contract distances exponentially, and summing
the Hölder variations of \(\psi\) gives a uniform bound on the variation
of \(S_n\psi\). For a fixed sufficiently small radius, the inverse image
branch of the ball at \(T^n x\) contains and is contained in balls at
\(x\) of radii comparable to \(e^{-S_n\psi(x)}\). The outer estimate uses
lifts of radial paths. For the inner estimate any path to the boundary
must map to a path traversing the given radius, with forward derivative
bounded on the branch by \(C e^{S_n\psi(x)}\). The same argument gives
distance comparability on smaller branch balls. Orbits remaining close
through time \(n\) belong to this branch by uniform local injectivity.

For fixed small \(\delta\) put \(N=\lfloor\log(\delta/t)/a\rfloor\) and
\(M_N(x)=\max_{0\le j\le N}\exp(S_j\psi(x)-aj)\).
Then
\[
 B_{d_0}\left(x,\frac{c_1t}{M_N(x)}\right)
 \subseteq B_{d_a}(x,t)
 \subseteq B_{d_0}\left(x,\frac{C_1t}{M_N(x)}\right).
 \tag{D13}
\]
For the second inclusion apply local comparability through each
\(j\le N\), since the \(d_a\) bound keeps all these iterates within
\(\delta\). For the first take \(N+C_0\) with
\(\lambda^{N+C_0}\operatorname{diam}(X)\le t\).
Since \(C_0\) is fixed, \(M_{N+C_0}\le C M_N\) and
\(t e^{S_{N+C_0}\psi(x)}/M_N(x)\le C t e^{a(N+C_0)}\) is bounded.
Taking \(c_1\) sufficiently small keeps the initial ball on this inverse
branch and all the discounted distances through \(N+C_0\) below \(t\).

On \(B_{d_a}(x,t)\) the function \(M_N\) is comparable to \(M_N(x)\)
by the same distortion estimates. Thus the measure with density
\(t^{-d}M_N^d\) against \(v\) assigns mass comparable to one to every
ball of radius \(t\) and also \(t/2\), since \(N\) then changes by a
bounded amount. Packing and covering give
\[
 N_{d_a}(t)\asymp t^{-d}\int\max_{0\le j\le N} e^{-adj} J_j\,dv.
 \tag{D14}
\]
As \(\int J_j\,dv=b^j\), away from \(ad=h\) the sum and maximum of
the integrals are comparable. This gives the asserted covering order.
For Hausdorff lower bounds use \(d_a\ge d_0\) and
\(\nu_0(B_{d_a}(x,t))\le C b^{-N}\le C' t^{h/a}\) by the Gibbs estimate.
These bounds also apply in the critical case.

**Critical case.** At \(ad=h\) put \(f_j=J_j/b^j\). The coboundary
case is immediate since \(f_j\) are then uniformly bounded above and
below. Otherwise let \(u>0\) satisfy \(\mathcal L_d u=u\).
Cauchy–Schwarz gives
\[
 \mathcal L_{d/2}\sqrt u\le\sqrt b\,\sqrt u .
\]
Equality everywhere would imply \(u(x)/J_1(x)=u(Tx)/b\) on every
fiber, the excluded coboundary. Integrating against the full-support
eigenmeasure gives \(p(d/2)<h/2\). For \(j<k\), change variables to obtain
\[
 \int\sqrt{f_j f_k}\,dv
 =\int\sqrt{f_{k-j}}\,dv
 =b^{-(k-j)/2}\int\mathcal L_{d/2}^{\,k-j}1\,dv
 \le C e^{-\eta(k-j)}
 \tag{D15}
\]
for some \(\eta>0\). Select indices \(0,K,2K,\ldots\le N\) with
\(\sum_{l\ge1}Ce^{-\eta lK}<1/2\). Their pointwise maximum is at least
their sum minus the sum of all pairwise minima. Integrating, (D15) shows
the maximum has integral at least half the number of selected indices.
The opposite \(O(N+1)\) bound is immediate. This proves the logarithmic
covering term.

Finally, the map \(T^j:(X,d_a)\to(X,d_0)\) is \(e^{aj}\)-Lipschitz.
Partitioning into Borel sets of injectivity gives
\(\mathcal H^d_{d_a}(E)\ge c\int_E f_j\,dv\) for every Borel \(E\) and
each \(j\), by the change of variables formula on each injective part.
Partition once more by the maximizing index through \(N\). The resulting
lower bound \(c\int\max_{j\le N} f_j\,dv\) for the whole space diverges.

For instance the expanding circle maps \(x\mapsto2x\) and
\(x\mapsto2x+\epsilon\sin(2\pi x)\), \(0<2\pi|\epsilon|<1\), have the
same orbit dimension at every discount. At \(a=\log2\) only the latter
has the extra logarithm. Its derivative at the fixed point zero is not
2, precluding the coboundary. For a product of such conformal systems
with the maximum metric, the dimensions in (D11) add and the critical
logarithmic factors multiply. Product packings and covers prove the box
claim, and products of the indicated Frostman probabilities prove the
Hausdorff lower bound.

## D5. Exact pressure law for projected graphs

Fix the conformal system of D4. Let \(H:X\to\mathbb R^l\) be a smooth
embedding, bi-Lipschitz by compactness and injective differential.
For \(m\ge1\) consider
\[
 Y(x)=\sum_{j\ge0}\lambda^j G_j H(T^j x),
 \tag{D16}
\]
with independent standard Gaussian \(m\)-by-\(l\) matrices \(G_j\).
There is no randomness in \(T\). The Gaussian law chooses a linear
measurement of the discounted path. In the uniformly faster case below
it can be replaced by finitely many coefficients.

**Theorem DG.** Almost surely the graph of (D16) has both Hausdorff
and box dimensions equal to
\[
 \mathcal D_m(a)=
 \begin{cases}
  \max(d,m+s),\qquad p(s)=ma,\ s\in[0,d],
                                  &ma\le h,\\
  \max(d,h/a),                     &ma\ge h .
 \end{cases}
 \tag{D17}
\]
The two expressions agree at equality. The upper bound holds for any
\(Y:X\to\mathbb R^m\) satisfying
\[
 |Y(x)-Y(y)|\le C d_a(x,y)L(d_a(x,y))^K
 \tag{D18}
\]
at small distances. The conclusion also holds for Lebesgue almost
every periodic choice \(G_{j+M}=G_j\) of sufficiently large period \(M\)
when \(a<\min\psi\).

**Upper bound.** Almost surely \(\|G_j\|\le C(j+1)\) by the Gaussian
tail bound. The series converges uniformly and the argument for (D10)
gives (D18) with \(K=2\). For any function satisfying (D18) the graph map
is Hölder of all orders below one from \(d_a\), so DC gives the upper
bound \(\max(d,h/a)\). This settles the second range.

In the first range consider a maximal ordinary \(r\)-separated set.
For each center \(x\) let \(n=n(x)\) be the first time
\(S_n\psi(x)\ge\log(\delta/r)\), with \(\delta>0\) a sufficiently small
constant. This time is \(O(L(r))\), and \(r e^{S_n\psi(x)}\) lies between
\(\delta\) and \(e^{\max\psi}\delta\). Thus the \(r\)-ball remains on the
chosen inverse branch through time \(n\). Its \(d_a\)-diameter is bounded
by \(C r M_n(x)\) using local distortion, since even the tail is bounded by
\(C\lambda^n\le C' r M_n(x)\). The graph over this ball requires at most
\(C L(r)^{K'} M_n(x)^m\) product balls of radius comparable to \(r\).
Here \(r M_n(x)\ge r\) and it tends to zero uniformly. The latter follows
also by splitting the maximum at any fixed time and using
\(r e^{S_j\psi(x)}\le C\delta\) for \(j\le n\).

Bound \(M_n^m\) by its defining sum of powers. On each disjoint
ordinary \(r/3\)-ball at the chosen centers, all \(S_j\psi\), \(j\le n\),
differ from the central values by bounded amounts. The total covering
cost is at most
\[
 C L(r)^{K'}r^{-d}\sum_{0\le j\le C L(r)}
 \int_{\{S_j\psi\le\log(1/r)+C\}}
       e^{m S_j\psi-maj}\,dv .
 \tag{D19}
\]
After changing variables by \(T^j\), the integrand on each preimage is
\(e^{-s S_j\psi-maj}e^{(m+s-d)S_j\psi}\). The last factor is at most
\(C r^{-(m+s-d)_+}\) on the restricted set. The sum of the first factors
is bounded by \(e^{-maj}\mathcal L_s^j1\le C\), since \(p(s)=ma\).
This proves the upper box estimate of (D17).

**Lower bound.** If the proposed dimension is \(d\), project horizontally.
Otherwise choose the Gibbs probability \(\nu_s\) at the indicated root
in the first range, and use \(s=0\) in the second. Write
\(\chi=\chi_s,\ H_*=H_s\). Then \(\chi>a\). Indeed in the first range
\(ma+s\chi=H_*\le d\chi\) and \(m+s>d\), and in the second
\(H_*=h>ad\).

At almost every \(x\) the Birkhoff averages \(S_n\psi(x)/n\) tend to
\(\chi\). The inverse branch comparison and Gibbs estimate imply
\[
 \lim_{t\downarrow0}\frac{\log\nu_s(B_{d_0}(x,t))}{\log t}
 =H_*/\chi .
\]
For detail choose \(n\) with \(S_n\psi(x)=\log(1/t)+O(1)\).
Bowen balls with times \(n\pm C\) and a fixed small radius sandwich
the ordinary ball when the constant \(C\) is sufficiently large, since
\(\min\psi>0\). Their logarithmic masses are
\(-np(s)-s S_n\psi(x)+O(1)\).
If \(d_0(x,y)=t\), the first time that the images are a fixed small
distance apart also satisfies \(S_n\psi(x)=\log(1/t)+O(1)\), by the
same distortion estimate. Consequently, for arbitrarily small
\(\varepsilon>0\), on a set of centers of positive measure and with
uniform constants,
\[
 \nu_s(B_{d_0}(x,t))\le C t^{H_*/\chi-\varepsilon},\qquad
 d_a(x,y)\ge c_0 t^{\,a/(\chi-\varepsilon)} .
 \tag{D20}
\]
One obtains uniformity by bounding the convergence thresholds on a
positive-measure subset.

For a fixed pair, the \(m\) coordinates of the increment in (D16) are
independent centered Gaussians of variance
\[
 \sum_j\lambda^{2j}|H(T^j x)-H(T^j y)|^2\ge c_1 d_a(x,y)^2.
\]
Restrict and normalize \(\nu_s\) to the set in (D20). Put
\(u=H_*/\chi-\varepsilon,\ \theta=a/(\chi-\varepsilon)<1\).
Dyadically summing the Gaussian small-ball estimate over ordinary
distances \(t\le r\), the expected mass of pairs within graph distance
\(r\) is bounded by
\[
 C\sum_{t\le r,\ t\ {\rm dyadic}}
    t^u\min(1,(r/t^\theta)^m)
 \le C' L(r)\,r^{\min(u/\theta,\ m+u-m\theta)}.
\]
Split at \(t=r^{1/\theta}\). Finite energies follow as in DP. Taking a
countable sequence \(\varepsilon\downarrow0\) gives the lower bound
\[
 \min\{H_*/a,\ m+(H_*-ma)/\chi\}.
\]
For \(ma\le h\) this is \(m+s\) since \(H_*=ma+s\chi\).
For \(ma\ge h\) it is \(h/a\) since \(H_*=h\). This proves (D17).

**Finitely many coefficients.** Suppose now \(\min\psi>a\).
For a small ordinary displacement let \(n\) be the first time the two
images reach a fixed small separation \(\delta\). Before that time,
local expansion by a factor \(u>e^a\) bounds the \(j\)-th discounted
difference of \(H\) by \(C\delta\lambda^n(\lambda u)^{-(n-j)}\).
After \(n\) use \(C\lambda^j\). Thus \(d_a(x,y)\asymp\lambda^n\).
In the vector of the \(M\) sums
\[
 Z_k(x)=\sum_{j\equiv k\bmod M}\lambda^j H(T^j x),\qquad 0\le k<M,
\]
the summand at time \(n\) has difference at least \(c\delta\lambda^n\).
All other differences in its residue class together have norm at most
\(C\lambda^n((\lambda u)^{-M}+\lambda^M)\), smaller than half that
bound for large \(M\). Thus \(Z\) has local two-sided Lipschitz estimates
in \(d_a\). Independent Gaussian projections of \(Z\) obey the same
small-ball estimate as (D16), and their coefficients have positive joint
density. This proves the finite version. The \(Z_k\) are also the discrete
Fourier transform, up to normalization and order, of the \(M\) ordinary
resolvents with discounts \(\lambda e^{2\pi i l/M}\). Alternatively any
one projected output is a discounted scalar observable on the cyclic
extension \((x,j)\mapsto(Tx,j+1\bmod M)\) started at phase zero. This
extra phase is a choice of readout.

## D6. Reading the pressure curve and distinguishing the data

At \(m=d\) and \(0<a<h/d\), formula (D17) gives a direct inverse
\[
 p\big(\mathcal D_d(a)-d\big)=da .
 \tag{D21}
\]
These dimensions, as \(a\) varies, determine \(p\) on \((0,d)\).
On the circle one scalar output suffices. For a genuinely nonlinear
example the two degree-two circle maps of D4 have distinct pressure at
\(s=1/2\) by (D15) and the strict eigenvalue inequality preceding it.
Their projected scalar graph dimensions consequently differ at
\(a=(\log 2)/2\), though their orbit-metric dimensions agree for every
\(a\). Taking \(2\pi|\epsilon|<2-\sqrt2\) puts both maps in the finite
periodic projection range at that discount.

There is also an exact-data formulation with a single finite bank of
periodic coefficients. Choose a nondegenerate compact interval of
discount rates in \((0,\min\psi)\) and one period sufficiently large
for that interval, by the uniform geometric tail bounds in D5. At a
countable dense set of rates the same generic matrix satisfies (D17)
simultaneously. The resulting pressure values determine the entire real
pressure curve by analyticity. Indeed the family \(\mathcal L_s\) on
Hölder functions depends analytically on \(s\), since \(\psi\) is bounded
and Hölder, and its principal eigenvalue is simple and isolated. Local
analytic perturbation at each real \(s\) gives real analyticity of
\(p(s)\). See the [transfer-operator account by Przytycki and Urbański](https://math.unt.edu/~urbanski/pubook/PUbook_last.pdf)
for this method. No uniform almost-sure assertion over uncountably many
rates or numerical stability of analytic continuation is required.

The derivative identifies the equilibrium expansion rate
\(-p'(s)=\chi_s\). This follows already from differentiability and the
supporting line supplied by the equilibrium state. Hence
\(H_s=p(s)-s p'(s)\) is recovered too. Losing the mark of which rate
was used would change this inverse problem.

The graph observations here are weaker than the full operator tested
in [WA and WI](weierstrass.md). WA compares the entire assignment from
\(C^r\) probes to responses modulo \(C^r\) errors. Its proof at equality
uses arbitrarily narrow probes with bounded \(C^r\) norms, and does not
give that conclusion for one unknown probe or for analytic inputs only.
WI uses an unbounded weighted derivative argument for individual orbit
points and needs its stated growth hypotheses. Its single-point
argument alone does not yield WA at a bounded critical weight. Conversely
the anisotropic graph formulas do not recover the signs of eigenvalues,
their eigenvectors, the affine shift, or the subthreshold spectrum.
A Lipschitz term added to a scalar function is invisible in these graph
dimensions, since it acts by a bi-Lipschitz shear on each projected graph.

The affine calculation is related to the shifted Lyapunov sums in
[estimation entropy](https://arxiv.org/abs/1605.03210). For an invertible
map the discounted finite horizon reverses to an exponentially weighted
orbit segment for the inverse map. The optimization in (D8) has the same
form as the anisotropic random-field graph law in
[Xiao, Theorem 6.1](https://www.stt.msu.edu/~xiaoyimi/anigaussian3.pdf).
Here the probes are finite projections of a deterministic scalar function
and translation separation derives the required increment bounds.
For one expanding circle coordinate the pressure root in (D17) is
classical in the [Bedford and subsequent Weierstrass graph literature](https://arxiv.org/abs/1503.06451).
For analytic vector seeds over a linear circle base,
[the high-dimensional Weierstrass theorem](https://arxiv.org/abs/2404.06778)
addresses fixed, periodically repeated seeds without the Gaussian law in
(D16). The facts to distinguish here are the finite-translation recovery
of several distinct expansion rates, the critical covering correction,
and the regime of the nonlinear pressure inverse. Priority has not
been established.
