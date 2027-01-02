# One ordinary heat time already forces exponential growth

Keep the circle sensor of [HI](heat-infinite.md) at one fixed
positive time. Under the stationary concentration condition (AC2)
the jump-ball bound improves from a power to
\[
                          V(N)\ge c\,2^{N/2}/N
                       \quad\text{for every sufficiently large }N .
                       \tag{RH1}
\]
This excludes **every finite placement dimension** for directed
models in that class, regardless of reversibility. It works for
the ordinary heat multiplier \(q^{j^2}\) and also for every
\(q^{|j|^\gamma}\), \(1<\gamma<2\), with the same analytic sensor.
The Poisson endpoint \(\gamma=1\) has the one-dimensional model
of [PO](matrix-time.md). No limit in the measured clock is used.

The argument avoids inverting the ill-conditioned matrix of
columns at the constant vector. Short words contain many
linearly independent matrices whose mass lies close to the union
of a small row space and a small column space in the precise
sense of Section 4. The Hilbert–Schmidt cyclic cut counts these
directions without any loss from the sizes of their coefficients.
Sections 2–5 first give a shorter commutative version with
growth \(\exp(c\sqrt N)\). Section 6 keeps the order of the
indices and proves the stated exponential bound.

## 1. A one-time form of the cyclic count

For the symmetric transfers \(X_i=K^{1/2}M_{f_i}K^{1/2}\)
including the blank \(K\), let \(\mathcal U_L\) be the
complex span of all nonempty products through length \(L\).
Assume cyclicity at \(1\), which holds for the separating pair
of HI. The closed cyclic span reduces the transfers and \(K\).
Its projection commutes with multiplication by every mark by
injectivity and dense range of \(K^{1/2}\). It contains the
polynomial algebra of the marks and hence is full.

Suppose \(A_1,\ldots,A_D\) are Hilbert–Schmidt orthonormal in
\(\mathcal U_L\), and \(E,F\) are finite-rank orthogonal
projections. Then
\[
             \sum_{\alpha=1}^D\|E A_\alpha F\|_{\rm HS}^2
                \le V(L)\sqrt{\operatorname{rank}E\,
                                       \operatorname{rank}F}.
             \tag{RH2}
\]
Here and below (AC2) is
\(\log N_\pi(e^{-u})=o(u)\) for the number of largest site masses
needed to capture probability \(1-e^{-u}\).

To justify (RH2), take a real Hilbert–Schmidt orthonormal basis
\(B_j\) for the full real word span, closed under taking
adjoints. Write \(\Phi(H)=\sum B_j H B_j^*\). The
[cyclic argument M §§1–2](multiplicities.md) gives
\(\|\Phi\|_{{\rm HS}\to{\rm HS}}\le V(L)\). Here every
operator is already a list at one clock, so no spectral
interpolation is required. For precision, the tensor
\(T=\sum B_j\otimes B_j\) on the real product space is
self-adjoint by the adjoint symmetry of the span. Given
\(\epsilon>0\) choose an orthogonal projection \(Q\) onto a
fixed finite span of prepared word columns so that a unit
vector in \(Q\otimes Q\) has absolute Rayleigh quotient at
least \(\|T\|-\epsilon\), by cyclicity. In the matrix indexed by
two strings of \(k\) basis labels with entries
\[
                \operatorname{tr}
               (Q B_{i_1}B_{j_1}\cdots B_{i_k} B_{j_k})
\]
the operator norm is at most one by contracting the two
orthonormal tensor bases through a permutation of their legs
with \(Q\) on the final link. Squaring the entries and summing
gives \(\operatorname{tr}((Q\otimes Q)T^{2k})\), at least
\((\|T\|-\epsilon)^{2k}\) for \(0<\epsilon<\|T\|\).

Evaluate the same entries by formal hidden word expansion.
Cut at the \(2k-1\) seams of the displayed block product.
With the first cut restricted to a core of mass
\(1-e^{-Ck}\), the matrix rank is at most
\(\operatorname{rank}(Q)\exp(o(k))V(L)^{2k-2}\) by (AC2).
The omitted Frobenius norm is at most \(C_0^k e^{-Ck}\)
by stationarity, absolute list costs and matrix size. Fix \(C\)
large after the lists and \(Q\), then take the \(2k\)-th
root in the squared-norm estimate. This proves the asserted
bound. Complexification preserves it. The sum of squared
compressions for a full complex orthonormal basis is
\(\langle E,\Phi(F)\rangle_{\rm HS}\), since \(\Phi\) is
unchanged under a unitary choice of basis. Extend the chosen
family and use nonnegativity to conclude (RH2).

## 2. Short words contain a polynomial algebra of interval statistics

Use Fourier indices in \(\mathbb Z\), with
\[
   D_j=q^{|j|^\gamma},\qquad
   X=K^{1/2}M_F K^{1/2},\quad
   F=\sum_{j\ge1}a^j e_j,\qquad
   X_{ij}=a^{i-j}\sqrt{D_iD_j}\,1_{i>j},
             \qquad 0<q,a<1 .
\]
This \(X\) is a complex linear combination of the real
transfers and the blank. For \(r\ge1\) set
\[
        T_r(i)=\sum_{u<i}D_u^r+\tfrac12D_i^r
                                -\tfrac12\sum_{u\in\mathbb Z} D_u^r .
\]
These bounded real diagonal sequences are odd under index
negation. They are auxiliary proof devices. The exact identity
\[
       [T_r,X]=XK^{r-1}X+\tfrac12(K^rX+XK^r),\qquad
       [T_r,K]=0
       \tag{RH3}
\]
follows by summing the strictly intermediate indices and
the two endpoints. The commutator acts by the product rule.
Thus taking it on any word in \(K,X\) increases its length
by only \(r\), and the result remains in the measured span.
In particular all the following matrices, for any fixed
integer \(b\ge1\) and any subset \(S\subset\{1,\ldots,m\}\),
are available through length \(L=1+b+m(m+1)/2\):
\[
     M_S(i,j)=1_{i>j}\,a^{i-j}\sqrt{D_iD_j}\,D_j^b
                         \prod_{r\in S}(T_r(i)-T_r(j)).
                         \tag{RH4}
\]
These use neither the isolated \(T_r\)'s as measured marks
nor an inverse power of heat. In (RH3) at \(r=1\) the product
with \(K^0\) is simply \(X^2\).

## 3. Independence

Take \(m\) divisible by four and keep the
\(D=\binom m{m/2}\) subsets of size \(m/2\). These matrices
are linearly independent already in the column \(j=0\).
Indeed after removing a nonzero row factor, this column has
entries at \(i=n>0\)
\[
                 \prod_{r\in S}
                   \left(H_r(n)+\tfrac12 D_n^r-\tfrac12\right),
                  \quad H_r(n)=\sum_{0\le j<n}D_j^r .
                  \tag{RH5}
\]
For \(\gamma=2\), multiply out using strict ordering of the
summation indices and merging ties. The terms of maximal
length are all the nested sums \(H_w(n)\) with \(w\) a
permutation of \(S\), each once. All other terms have
shorter length with coefficients in
\(\mathbb C(q^n,q^{n^2})\). The disjoint maximal-length lists
and [HI §2](heat-infinite.md) prove independence.

For \(1<\gamma<2\) instead write each factor as a constant
minus
\[
                       \tfrac12 D_n^r+\sum_{j>n}D_j^r .
\]
By sorting and merging indices the products expand into strict
tails with first index **equal to** \(n\), or first index
**greater than** \(n\), and the constant. The maximal-length
tails with first index equal to \(n\) and lists given by the
permutations of \(S\) have coefficient
\((-1)^{|S|}/2\). No other subset contributes to the same
maximal-length lists.

For clarity, the strict-tail independence proof of
[HI §5.1](heat-infinite.md) works for these two kinds together.
Each list has a unique least offset tuple beginning at
\(h=0\) or \(1\) and continuing by ones. Encode it by a
finite exponent list \((r_0,r_1,\ldots)\) with exactly \(h\)
leading zeros and all positive entries thereafter until the
end. Its least-index contribution is
\(\exp(-t\sum_j r_j(n+j)^\gamma)\), \(t=-\log q\).
All other contributions are smaller in total by a relative
\(O(e^{-c n^{\gamma-1}})\) for each fixed list. After removing
the constant, choose the least pair
\((\sum r_j,\sum j r_j)\) in any proposed nontrivial relation.
After factoring out the common first two orders, the remaining
leading sum for that pair has a convergent expansion in
\((1/n)^{u+(2-\gamma)v}\), \(u,v\ge0\) integers, by the
binomial series and exponentiation. Exponential smallness
forces the sum to vanish identically as a germ in positive
real \(n\), since only finitely many powers occur under each
bound. Continue around a single \(-j\) where the lists differ
after zero padding. The corresponding \(r_j\) is multiplied
by \(e^{2\pi i\gamma}\). On return to the positive ray, the
group with largest \(r_j\) dominates the other groups by an
exponential in \(n^\gamma\), since
\(1-\operatorname{Re}e^{2\pi i\gamma}>0\). Divide by that
group's common new factor; its original normalized subsum is
exponentially small and hence vanishes by the same expansion.
Iteration gives an impossible single-term identity. This
proves the required independence.

## 4. Removing the triangular cutoff at small relative cost

Choose \(b\) once with \(q^b/a^2\le1/4\). For a linear
combination \(M\) of the selected matrices let
\[
 P(i,j)=\sum_{|S|=m/2} c_S\prod_{r\in S}(T_r(i)-T_r(j)).
\]
The parity of \(m/2\) and oddness of the \(T_r\)'s give
\[
       P(i,j)=P(j,i)=P(-j,-i),\qquad P(i,i)=0 .
\]
Define the auxiliary matrix
\[
       N(i,j)=1_{i\ge0}\, a^{i-j}\sqrt{D_iD_j}\,D_j^b P(i,j)
                       \qquad(j\in\mathbb Z).
                       \tag{RH6}
\]
All these kernels are Hilbert–Schmidt since \(\gamma>1\).
They need not be word operators. They have the following
uniform approximation property on the **whole span**:
\[
                       \|M-N\|_{\rm HS}^2
                           \le \tfrac18\|M\|_{\rm HS}^2 .
                           \tag{RH7}
\]
For \(0\le i<j\) the extra entry in \(N\) equals the
retained entry \(M(j,i)\) times
\[
       a^{-2(j-i)} q^{b(j^\gamma-i^\gamma)}
                \le(q^b/a^2)^{j-i}\le1/4 .
\]
For \(j<i<0\), the missing \(M(i,j)\) is the retained
\(M(-j,-i)\) times \(q^{b(|j|^\gamma-|i|^\gamma)}\le1/4\).
Each comparison is injective on its index set. The diagonal
vanishes, and the crossing region \(j<0\le i\) is unchanged.
Adding the two squared bounds proves (RH7). The right heat
power and the two separate reflection identities are both
used in this estimate.

## 5. Counting the large Hilbert–Schmidt directions

Let \(E_u\) project onto the span of the following vectors,
and \(F_u\) onto the span of the second family, for
\(S\subset\{1,\ldots,m\}\) of cardinality at most \(u\):
\[
 \begin{split}
         &1_{i\ge0}a^i\sqrt{D_i}\prod_{r\in S}T_r(i),\\
         &a^{-j}D_j^{b+1/2}\prod_{r\in S}T_r(j).
 \end{split}
\]
Put \(s=m/4\), \(l=m/2\). Expansion of (RH6) by the two
endpoints shows that \(N\) lies in the sum of the two
Hilbert–Schmidt subspaces
\[
      E_s\,{\rm HS}\,F_l\quad+\quad E_l\,{\rm HS}\,F_s .
\]
Indeed at least one side of every expansion monomial uses at
most \(m/4\) different factors. The projections onto the two
subspaces commute by nesting on each side. Hence (RH7) gives
for every \(M\) in the selected word span
\[
          \|E_s M F_l\|_{\rm HS}^2+
          \|E_l M F_s\|_{\rm HS}^2
                     \ge \tfrac78\|M\|_{\rm HS}^2 .
\]
Take an orthonormal basis of this span, of size \(D\) by
Section 3. The estimates
\[
      D\ge 2^m/(m+1),\quad
      \operatorname{rank} E_l,\operatorname{rank} F_l\le2^m,
      \quad
      \operatorname{rank} E_s,\operatorname{rank} F_s
                            \le e^{mH(1/4)}
\]
use \(H(x)=-x\log x-(1-x)\log(1-x)\) and the binomial
bound. Apply (RH2) to each rectangle and sum. It follows that
\[
       V\big(1+b+m(m+1)/2\big)
          \ \ge\ \frac{7}{16(m+1)}
                \exp\!\left[\frac m2(\log2-H(1/4))\right].
                 \tag{RH8}
\]
The exponent is positive. Consecutive multiples of four give
the stretched-exponential bound by monotonicity.

Nothing in Sections 2–5 assumes a bound on the condition
number needed to synthesize the orthonormal operator basis.
At each fixed \(m\) this cost is finite. Section 1 takes
the repetition limit first and is thereby insensitive to it.
This avoids the high-frequency filtering loss in (HI7).

## 6. Ordered interval sums and the exponential bound

Give the noncommuting symbols \(e_r\), \(r\ge1\), weights \(r\).
Use series in their concatenation algebra, truncated at total
weight \(m\), including the empty word. Write \(\ell(w)\) for
length and \(|w|\) for weight. At every integer \(j\) put
\[
       B_j=\exp\Big(\sum_{r=1}^m D_j^r e_r\Big),\qquad
       S(i)=\Big(\prod_{j<i}^{\longrightarrow} B_j\Big) B_i^{1/2},
\]
where the arrow means increasing order, and fractional powers
use the indicated exponential with rescaled exponent.
All these series and their inverses have bounded coefficients
over the integer line at fixed \(m\). Indeed
\(\sum_{j\in\mathbb Z}\sum_{r=1}^m D_j^r<\infty\),
and the coefficient \(\ell^1\)-norm on the truncated algebra
is submultiplicative. Write
\[
       P_w(i,j)=[w]\, S(j)^{-1}S(i).
\]
For \(i>j\) the product after cancellation is exactly
\[
                  B_j^{1/2} B_{j+1}\cdots B_{i-1} B_i^{1/2}.
                  \tag{RH9}
\]

### 6.1. Implementation and symmetries

For every nonempty word \(w\), the matrix
\[
       1_{i>j}\,a^{i-j}\sqrt{D_iD_j}\,D_j^b P_w(i,j)
                  \tag{RH10}
\]
belongs to \(\mathcal U_{1+b+|w|}\). Expand (RH9) by assigning
the letters in order to weakly increasing indices between
\(j\) and \(i\), including both endpoints. Equal indices form
consecutive blocks. A block of \(p\) letters of total weight
\(v\) at an interior index \(u\) contributes \(D_u^v/p!\);
at an endpoint it has the extra factor \(2^{-p}\). For a
fixed splitting into blocks use \(X\) for each strict increase,
including the first and last gap to the endpoints. At a
nonempty internal block insert \(K^{v-1}\) between the two
neighboring \(X\)'s, whose product already supplies \(D_u\).
Use \(K^v\) at either occupied endpoint. A missing endpoint
block contributes no extra power. This sums over exactly the
strict intermediate indices, with coefficient from the block
factorials and half weights. With \(l\) internal blocks there
are \(l+1\) occurrences of \(X\), so the total length after
right multiplication by \(K^b\) is \(1+b+|w|\). The construction
also covers two empty endpoints or no internal blocks.

Let \(\bar w\) in this section denote the word read backwards.
The symmetry \(D_{-j}=D_j\) reverses (RH9) under
\((i,j)\mapsto(-j,-i)\). Within a single exponential the
coefficient of a block equals that of its reversal. Inverting
the product reverses the factors and changes each letter sign.
Thus for all pairs,
\[
       P_w(-j,-i)=P_{\bar w}(i,j),\qquad
       P_w(j,i)=(-1)^{\ell(w)} P_{\bar w}(i,j).
\]
At \(i=j\) the coefficient of every nonempty word is zero.
Use words of weight \(m\ge2\) with **even** length, choosing
one representative of each reversal orbit, and replace \(P_w\)
by \(P_w+P_{\bar w}\). The two identities required in Section 4
hold. Among the \(2^{m-1}\) compositions of \(m\), exactly
\(2^{m-2}\) have even length by parity of the subset of
the \(m-1\) possible break positions. There are at least
\(2^{m-3}\) reversal orbits.

### 6.2. Independence of the ordered matrices

The functions \(P_w(n,0)\), \(n>0\), are linearly independent
as \(w\) ranges over all nonempty words through weight \(m\).
For \(\gamma=2\), the strictly increasing assignments to the
indices \(0,\ldots,n-1\) give \(H_w(n)\), except for a
half weight when the first index is zero. The latter correction
is a shorter nested sum over \(1,\ldots,n-1\), itself
triangular in the ordinary \(H\)'s by removing the possible
index zero. Every tie between letters or nonempty final
endpoint at \(n\) also leaves fewer nested indices, with
polynomial coefficients in \(D_n\). Thus
\[
       P_w(n,0)= H_w(n)+
                 \sum_{\ell(v)<\ell(w)} c_{wv}(D_n)H_v(n).
\]
The field independence in HI §2 proves the assertion.

For \(1<\gamma<2\), write (RH9) from zero to \(n\) as
\[
       \left(B_0^{1/2}\prod_{j\ge1}^{\longrightarrow}B_j\right)
       \left(B_n^{1/2}\prod_{j>n}^{\longrightarrow}B_j\right)^{-1}.
\]
The first factor is fixed. An assignment using any nonempty
part of it leaves strictly fewer letters in the tail. The
second factor expands in decreasing index order with a sign
\((-1)^{\text{length}}\). Sorting in increasing order, the
two maximal-length strict tails have list \(\bar w\), with
first index equal to \(n\) or greater than \(n\) and
respective extra factors \(1/2\) and \(1\). Every tie has
smaller length. Section 3's two-endpoint independence therefore
applies again. In both cases the disjoint reversal sums remain
independent, proving that the selected operator span has
dimension at least \(2^{m-3}\).

### 6.3. Cutting at every possible weight

For a linear combination of the selected matrices use (RH6)
with the corresponding combination of \(P_w+P_{\bar w}\).
The relative estimate (RH7) holds verbatim. Now the **unmasked**
endpoint factorization is exact:
\[
            P_w(i,j)=
              \sum_{w=uv}\big([u]S(j)^{-1}\big)\big([v]S(i)\big).
              \tag{RH11}
\]
Let \(E_p\) project onto the span of the row vectors with entries
\(1_{i\ge0}a^i\sqrt{D_i}[v]S(i)\) for \(|v|\le p\), including
the empty word. Let \(F_p\) use the column functions with entries
\(a^{-j}D_j^{b+1/2}[u]S(j)^{-1}\) for \(|u|\le p\).
The vectors are real and square summable, and both projections
have rank at most \(2^p\), the number of compositions through
weight \(p\) including the empty word.

By (RH11) every auxiliary \(N\) lies in
\[
             \sum_{p=0}^m E_p\,{\rm HS}\,F_{m-p}.
\]
All these rectangular projections commute because both families
of spatial projections are nested. By (RH7), for each unit
matrix in the selected span the sum of squared projection
norms is at least \(7/8\). Taking a Hilbert–Schmidt orthonormal
basis of this span and using (RH2) on each rectangle gives
\[
       \tfrac78\,2^{m-3}
           \le V(1+b+m)\sum_{p=0}^m\sqrt{2^p2^{m-p}}
           =(m+1)2^{m/2}V(1+b+m).
           \tag{RH12}
\]
Since \(b\) is fixed, this is (RH1).

## 7. What an unconcentrated realization would have to do

Keep the same sensor, \(1<\gamma\le2\), and any positive time.
Suppose \(V(L)\) is polynomially bounded, as for separated
bounded jumps in **any** fixed dimension. Drop (AC2). Use
the conditional forward-minus-reversed-past probability
vectors \(d_l\) from [N1](no-decay.md). Then
\[
       \liminf_{l\to\infty}\frac1l
            \log\dim\operatorname{span}\{d_l(x):\pi_x>0\}
                         \ \ge\ \tfrac12\log 2 .
                         \tag{RH13}
\]
More quantitatively, for every \(a<\tfrac12\log 2\), \(a>0\),
the affine tube bound (N2) and the covariance and entropy
conclusions of Section 6 of that note hold with spaces of
dimension through \(e^{al}\), after changing constants.
For the posterior version retain the positive likelihood
floor of that result. One may take a weak bounded likelihood
alphabet spanning the two real sensors and blank. There is
no restriction here on the oscillation or recurrence of
the hidden site marks.

### 7.1. A high-rank scalar matrix

Fix \(m\) and \(L=1+b+m\). The proof of (RH12) before
invoking concentration shows that the cyclic norm
\(\lambda_L=\|\Phi_{\mathcal U_L}\|\) satisfies
\[
                \lambda_L\ge c_0 2^{m/2}/(m+1).
\]
Choose a fixed preparation \(Q\) as in Section 1 so the
cyclic matrices \(H_k\) have norm at most one and squared
Frobenius norm at least \((\lambda_L/2)^{2k}\). They have
size \(p^k\), where \(p=\dim\mathcal U_L\) is fixed. Choosing
\(c_L\) sufficiently large makes \(p^k e^{-2c_L k}\)
negligible relative to this bound. Thus at least
\[
                         s_k\ge\tfrac12(\lambda_L/2)^{2k}
\]
singular values are at least \(e^{-c_L k}\) for all large
\(k\). Use a left and right singular compression, and divide
the selected rows by their singular values. The matrix now
has stationary mean \(I_{s_k}\). All coefficients of the
corresponding linear statistics of observed words are at
most \(e^{C_L k}\), including sums over labels. The same bound
holds for the Frobenius norm of the matrix of conditional
means in \(L^2\) on the continuum. This follows either from
the norm-one Hilbert–Schmidt letters or by the fixed absolute
expansion costs and the observation probabilities.

### 7.2. Centering at sublinear cost

The selector identity used in (N4) need only hold up to a
fixed sufficiently small error in Frobenius norm at each
continuum state. Before every compressed list prepend the
same signed blank polynomial
\[
          R_q=K^q\prod_{j=1}^q
                    \frac{K-q_0^{j^\gamma}I}{1-q_0^{j^\gamma}},
                  \qquad q_0=e^{-t},
\]
where \(q_0\) is the original heat parameter and \(q\) now
denotes an integer. It fixes the unit and costs at most \(2q\)
ticks. The coefficient one-norm is uniformly bounded by
\(\prod_{j\ge1}(1+q_0^{j^\gamma})/(1-q_0^{j^\gamma})\).
Off the unit its operator norm is at most
\(C e^{-t q(q+1)^\gamma}\), by the zeroed levels and the
remaining heat power. The actual forward conditional column
of a list of symmetric letter transfers has an extra initial
\(K^{1/2}\) on the continuum, since it starts with a full
step before the first reading. This half-heat maps \(L^2\)
to bounded functions by the summable spectrum. Thus the
conditional means of the resulting statistics minus the
identity are at most \(1/100\) in Frobenius norm uniformly
over the continuum state by taking
\(q=\lceil C'_L k^{1/(\gamma+1)}\rceil\). The assertion holds
also for the backward means by continuum reversal. The
stationary means remain exactly zero after subtraction.
Consequently the observed cross term of the two centered
matrices, paired through any orthogonal projection as in
Section 4 of N, has mean at most \(10^{-4}\) in absolute
value by conditional independence. This is smaller than
the fixed tolerance there. Both heat types have uniform
mixing of bounded observations: a sufficiently high power
has a density uniformly close to one by Fourier summability.

The hidden matrix of conditional means **before** subtracting
the identity has rank at most
\[
           r_k=\operatorname{rank}(Q)
             \, V(2q+C_Q+L)\,V(L)^{2k-2}
\]
at each site and in each orientation. Indeed the prefixed
steps and the fixed endpoint preparation only enlarge the
first cut neighborhood. The alternating factorization applies
before the numerical singular compressions and cannot gain
rank under them. The maximum word length is
\(l_k=2kL+2q+O_Q(1)\), with a common upper bound of this
form available by final blank padding. Therefore
\[
        \liminf_{k\to\infty}\frac1{l_k}\log(s_k/r_k)
             \ge \frac{\log(\lambda_L/2)-\log V(L)}{L}.
\]
The right side exceeds any given \(a<\tfrac12\log 2\) by
choosing \(m\) sufficiently large **before** taking the
repetition limit. Padding from the largest \(l_k\le l\)
does not change the rate, since successive differences stay
bounded at each fixed \(L\).

Thus \((\lfloor e^{al}\rfloor+2)r_k<s_k\) at every large
length. The separation argument (N5), empirical replacement
in (N6) and the affine tube proof apply with the indicated
small cross error. For the posterior argument the bounding
half-step kernels are strictly positive. Indeed the quarter
step is nonnegative by the heat or subordination argument of
HI and has a nonzero real-analytic density by Fourier decay.
Its density is positive on an open dense set, so convolution
with itself is strictly positive. The quantitative covariance argument of Section 6
uses the same cross estimate. This proves (RH13) and the
claimed tube bounds.

### 7.3. The cost of a low-entropy common spatial table

There is also a quantitative spatial test independent of the
stationary tails. On a line number the occupied sites in
increasing order, using bandwidth \(A\ge1\). Form the compact
shift hull at infinity of their local probability tables,
including the marks, and fill missing addresses with zeros
as in [S21–S23](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction2.md).
For every exact model as in Section 7 it satisfies
\[
                    h_{\rm top}\ge \frac{\log 2}{4A}.
                    \tag{RH14}
\]
Indeed use the scalar matrix before numerical compression
in Section 7.1. Its \(s_k\) significant singular values are
at least \(e^{-c_L k}\). Group by the radius-\(A(2kL+C_Q)\)
arrays at the initial site. At fixed relative cut displacements
the column factors are degree \(O_L(k)\) polynomials in
\(O_L(k)\) variables from this array. The two endpoint
preparations cost a fixed sum over the prepared basis.
Include also the first cut displacement, at a fixed cost
\(V(C_Q+L)\). Within a ball of small sup radius \(\delta\)
expand the column factors through degree \(\alpha k\) in
differences from its center. As in S21 the matrix error
is bounded by \(C_{L,Q}^k\delta^{\alpha k}\): the uniform
finite path counts, absolute list costs and matrix dimensions
are only exponential at fixed \(L,Q\). The stationary initial
weights sum to one. The monomial count is at most
\(\exp[O_{L,Q}(\alpha\log(1/\alpha))k+o(k)]\).
Taking \(\alpha\) small and then \(\delta\) small makes the
extra rank rate per \(k\) arbitrarily small and the error
smaller than \(e^{-c_Lk}\). Thus for interval length
\(4AkL+O_Q(1)\) the necessary logarithmic covering rate per
index is at least
\[
           \frac{2\log(\lambda_L/2)-2\log V(L)}{4AL}
\]
up to an arbitrarily small loss. Passing to the hull at
infinity uses S23's fixed-length block argument: sufficiently
remote subblocks of each fixed length lie close to subblocks
in the hull, and intervals meeting the fixed core cost only
linearly many exceptions. Let \(L\) grow. The exponential
cyclic estimate and polynomial ball bound give (RH14).
In particular a finite table alphabet of small entropy
cannot evade the one-clock obstruction by assigning unusually
heavy masses at infinity.

## 8. Checks of the earlier estimates and their scope

* In HI §2 the shift automorphism on the Gaussian sequences
  is injective on the indicated field, since a nonzero
  polynomial has an eventually dominant monomial. In the
  difference-equation argument a pole away from zero would
  force the whole infinite dilation orbit. In a minimal
  normalized relation subtracting the shifted relation drops
  the largest word. The step at each maximal-length prefix
  then uses distinct powers of \(y\); no independence of
  products of sums was assumed. This is also why repeated
  letters and the half weights in (RH9) are harmless.
* In HI §3 the error in the nonzero-mean preparation has
  Gaussian weight \(m+1\) with the prefactor \(a^{-n}\).
  Every subsequent extension by a positive letter adds a
  constant and a smaller tail after subtraction of the limit.
  This keeps the error negligible against the first nonzero
  analytic coefficient at weight at most \(m\). For fractional
  heat the leading-pair argument is needed in its place.
  The reversible row identity uses self-adjointness in both
  time orientations and positive exterior waits. It needs
  no positive-semidefinite assumption on the hidden step.
* The constants in (HI5)–(HI7) are consistent: the sorted
  derivatives are separated for \(n\ge10m^2\), the order
  \(m^7\) of cumulative scaling follows by telescoping the
  \(k\)-terms, and \(L\asymp m^{7/3}\) absorbs that loss in
  the approximate return. In the fractional version the two
  strict restrictions on \(\theta\) control both
  \(B\log D\) and \(B^2 D^{\gamma-2}\) relative to
  \(D^{\gamma-1}\). The loss of power in those arguments
  is from conditioning, not exact dependence of columns.
* In N the two empirical substitutions in the cross term
  require opposite filtrations. The future innovation is
  centered with the backward prediction already known at
  the state; the backward innovation is then centered with
  the future observation known. Disjoint windows make both
  martingale orderings valid. For adaptive offsets one
  conditions first just on the erasure mask for the hidden
  estimate, and only then on the whole ordinary record for
  the fresh-test estimate. The subspaces remain deterministic.
  These distinctions are needed in Section 7.2.
* The qualitative floor-free posterior argument N §§8.1–8.4
  uses ergodicity of an individual hidden class and the
  positive-measure history spanning property. The posterior
  path of a zero-rate site factor is determined by the
  current hidden site and the ordinary record, hence countably
  atomic. Shift invariance of the realized posterior mass then
  gives uniform finite support. On a directional coset,
  antisymmetrizing the two half-history densities really leaves
  finite rank, so the nonzero grid determinant excludes every
  nonzero posterior antisymmetry value. This qualitative
  conclusion does not replace the quantitative floor assumption
  in (N2).

Thus the concentrated directed dimension question for this
sensor is settled at a single time for every \(1<\gamma\le2\).
The unconcentrated conclusions (RH13)–(RH14) are necessary
conditions, and the full unrestricted directed existence
question is open in this argument.
