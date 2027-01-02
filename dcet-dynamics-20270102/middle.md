# Every intermediate predictive exponent at a fixed heat tick

There is a genuine continuum between the cubic Fourier cost of [PC](predict.md) and the quadratic cost of [BP](check-predict.md). On the circle take two one-sided **entire** Fourier series, one on each parity of the positive frequencies, with coefficients $\exp(-a n^s)$ for $s>2$. Measure their real and imaginary parts and the first character by a finite probability alphabet. Then the exact high-precision rank is asymptotic to a constant times
$$
                           u^{1/(3-2/s)} .
$$
In dimension $d$ the corresponding product example has power $d/(3-2/s)$, strictly between $d/3$ and $d/2$. The exponent and the sharp coefficient hold for every positive tick of the same sensor. No subsequence of tolerances is required. Parity separation suppresses competition between adjacent optimal jumps in a discrete convex action.

**Binary versions.** Section 9 gives one explicit entire binary observation on a circle with the true intermediate power for **every** positive tick. Section 8 gives it for one binary observation on every flat torus, including oblique metrics, with the tick fixed before the draw. These binary results give two-sided constants. Section 6 handles the simultaneous generic spatial obstruction and its distinct quantifiers. Section 10 gives the sharp stationary transition-emission and one-record testing exponents, also for the original cubic-cost experiments.

## 1. A convex lattice action with growing jumps

Fix $a>0$, $s>2$, and the positive circle heat exponent $t>0$ so that $Ke_n=e^{-t n^2}e_n$, $e_n(x)=e^{inx}$. Write
$$
    \gamma=2/s,\quad h=3-\gamma,\quad
    b=\left(\frac{t}{a(s-1)}\right)^{1/s},\qquad
    c=\frac{as b^{s-1}}{h}.
$$
For $n\ge1$ define $A(0)=0$ and
$$
              A(n)=t n^2+\min_{0\le q<n}
                                \{A(q)+a(n-q)^s\}.              \tag{I1}
$$
Extend $A$ evenly to all integers. Thus $A(n)$ is a positive-increment path cost, with the new location charged the heat cost and each jump charged its Fourier cost.

**Lemma.** The sequence on nonnegative integers is strictly convex, $A(n)\sim c n^h$, and every minimizing jump $j_n=n-q$ satisfies $j_n\sim b n^\gamma$. Writing $a_n=A(n)-A(n-1)$,
$$
         a_n\sim ch n^{2-\gamma},\qquad
                       a_{n+1}-a_n=O(n^{1-\gamma}).             \tag{I2}
$$

For convexity put $b_j=a(j^s-(j-1)^s)$ and denote by $d_n$ the $n$-th entry of the increasing merge of the two lists $(a_i),(b_j)$, with multiplicity. Then
$$
                          a_n=t(2n-1)+d_n .                     \tag{I3}
$$
To avoid using convexity circularly, construct the lists inductively. At step $n$ take the $n$-th smallest of $a_1,\ldots,a_{n-1}$ and all the $b_j$, then use (I3) to append $a_n$. The new $a_n$ is strictly bigger than the chosen value, so earlier order statistics persist and $d_n$ is nondecreasing. The partial sums of $a_i$ are strictly convex. The sum of the $n$ smallest merged entries equals the minimum of the two prefix sums of combined length $n$, since each separate list is increasing. It never needs the $n$-th $a_i$ and hence uses at least one $b_j$. This is precisely (I1).

For the asymptotic, $W(x)=c x^h$ satisfies
$$
        \min_{z\ge0}\{t x^2+a z^s-W'(x)z\}=0
                      \quad\text{at }z=b x^\gamma .
$$
By convexity $W(n)-W(n-j)\le W'(n)j$, so (I1) gives $A(n)\ge W(n)$. Conversely, the rounded jump $j$ nearest $b n^\gamma$ belongs to $[1,n]$ for all large $n$ and gives
$$
        t n^2+a j^s=(1+o(1))(W(n)-W(n-j)).
$$
A fixed relative slack above one and a finite starting allowance give the upper bound by recursion. Convex difference quotients between $n$ and $(1\pm\epsilon)n$ now give the first assertion of (I2). In particular $d_n\sim ch n^{2-\gamma}$ by (I3). For every minimizing pair the number $j_n$ of $b_j$ among the first $n$ terms satisfies $b_{j_n}\le d_n\le b_{j_n+1}$, including ties. This proves the jump asymptotic since $\gamma(s-1)=2-\gamma$.

Finally, with $q=n-j_n$ one has $a_q\le d_n\le d_{n+1}\le a_{q+1}$ for large $n$, because the next unused $a$ is an available choice. Thus
$$
             a_{n+1}-a_n\le2t+(a_{q+1}-a_q).
$$
Iterating until a bounded range takes $O(n^{1-\gamma})$ steps since $q\le n-c_1n^\gamma$. This proves the second estimate of (I2).

The same action gives the inequality
$$
                     A(n)\le t n^2+a|j|^s+A(n-j)               \tag{I4}
$$
for all integer $n,j$. By symmetry take $n\ge0$. If $|n-j|\ge n$ it holds by monotonicity. Otherwise the positive step from $|n-j|$ to $n$ has length at most $|j|$.

## 2. The two parity transfers

Use the complex functions
$$
              f_\iota=\sum_{j\ge1,\ j\equiv\iota\ (2)}
                                    e^{-a j^s}e_j ,
                     \qquad\iota=0,1 .
$$
An observation means a finite probability tuple which linearly spans their real and imaginary parts, those of $e_1$, and the unit, and uses no other linear directions. One may use small independent affine perturbations of a common uniform alphabet and the final complementary likelihood, for seven categories. The functions extend holomorphically to every finite strip. The same fixed alphabet works for every $t>0$.

On a nonnegative frequency input $q$, conjugate $K M_{f_\iota}$ by the formal diagonal weight $e^{A(n)}$. The resulting positive matrix on the integer half-line has an entry at $q+j$ for each permitted increment $j$, of value
$$
                 \exp L_q(j),\quad
           L_q(j)=A(q+j)-t(q+j)^2-A(q)-a j^s\le0.               \tag{I5}
$$
We use this formula on weighted absolutely summable columns.

**Column estimate.** For all sufficiently large $q$, each parity matrix has column sum at $q$ at most $1+C\exp(-c_2 q^{2-2\gamma})$. Furthermore, if an entry equals one, all other entries in that column have sum at most the error term.

Here are details. For small $\epsilon>0$ and large $D$, all $j$ outside $[\epsilon q^\gamma,Dq^\gamma]$ have total contribution $O(e^{-c_3q^2})$. For $j\le q$ use $A(q+j)-A(q)\le C j q^{2-\gamma}$ by (I2), and absorb this by $t q^2/2$ for small $j$ or $a j^s/2$ for large $j$. For $j>q$ use $A(q+j)=O(j^{3-\gamma})=o(j^s)$, since $s>3-2/s$ for $s>2$. On the central interval the consecutive differences of $L_q$ are $d_{q+j}-b_j$ by (I3). Their next difference is at most
$$
              C q^{1-\gamma}-c_4 q^{\gamma(s-2)}
                                   \le -c_5 q^{2-2\gamma} .
$$
Thus $L_q$ is strongly concave on this interval of integers. Two distinct indices of the same parity have an integral midpoint. The value there exceeds their average by at least $c_6 q^{2-2\gamma}$, by summing the second-difference inequality, and it cannot exceed zero by (I4). At most one entry of each parity can therefore have logarithm above $-c_6 q^{2-2\gamma}/2$. Summing the others and absorbing the polynomial count proves both claims. The integer midpoint is why two parity channels are useful; it avoids all rate or near-tie assumptions.

## 3. A finite-history right inverse

Let $B$ be the operator in [PC](predict.md): conditional expectation of a finite or infinite future statistic given the unobserved present, with a first positive wait. Prepending the appropriate signed single reading realizes $K M_{f_\iota}$ on columns at a fixed cost factor in statistic supremum norm. The first character works the same way.

Choose $q_0$ so large that the product over $q\ge q_0$ of $1+C\exp(-c_2 q^{2-2\gamma})$ is at most $5/4$. At every $q$ in a fixed finite range one can produce the exact initial column $e^{-A(q)}e_q$ using the first character repeatedly. For a large target $n$ follow any minimizing path in (I1) backwards until first reaching a fixed bounded seed range. Choose the upper end of that range so large that the first such seed is at least $q_0$ whenever the target is outside the range. This is possible by $j_n=o(n)$. For targets already in the range use exact seeds.

Starting at the seed, apply the parity indicated by each successive optimal jump, without any further normalization. In the weighted coordinates of (I5) every chosen step has entry exactly one on the prescribed path. All entries are nonnegative. The minimal active frequency increases by at least one per step, so the entire weighted column has $\ell^1$ norm at most $5/4$, while its coefficient at $n$ is at least one. In particular it differs from the $n$-th unit vector by $\ell^1$ norm at most $1/4$. This use of the minimal active frequency does not assume that the other paths remain close to the selected one. The statistic producing the column has length $O(1+n^{1-\gamma})$ and supremum at most $\exp(O(1+n^{1-\gamma}))$ by the step count in §1. Complex conjugation supplies the negative half-line, and the unit gives frequency zero.

On any finite set of target frequencies the matrix of their **weighted projected** columns differs from identity by at most $1/4$ in the $\ell^1$ operator norm, hence has inverse bounded by $4/3$. Undo the diagonal weighting on the target. For any fixed cutoff $R$ this gives a linear cylinder map $G_R$ on the frequency ball $|n|\le R$ with
$$
       P_R B G_R=I,\qquad
       \|G_R\|_{2\to\infty}\le
               C\sqrt{1+R}\exp(A(\lfloor R\rfloor)+C R^{1-\gamma}),
       \qquad \operatorname{length}\le C(1+R^{1-\gamma}).        \tag{I6}
$$
Here $P_R$ is Fourier projection. The factor $\sqrt{1+R}$ absorbs conversion of Euclidean to sum norm. Blanks fill unequal durations at the far end. Conjugate symmetry or taking real and imaginary parts gives the real tests. For a single target column, allowing an arbitrary larger finite projection does not change the $\ell^1$ cost, since the inverse remains uniformly bounded.

## 4. Matching uniform Fourier decay

Write $\nu$ for the stationary half law and $\beta_n=B^*e_n$. Then for every $0<\eta<1$,
$$
                   \|\beta_n\|_\infty\le C_\eta
                                            e^{-(1-\eta)A(n)}.    \tag{I7}
$$
Indeed each letter has Fourier coefficients bounded by $C e^{-a|j|^s}$, including the finitely added low frequencies after adjusting $C$. The normalized Fourier recursion from PC §2 for the conditional column $a_{iw}=K M_i a_w$ costs a fixed factor by the uniform positive heat kernel. Weight its absolute coefficients by $e^{(1-\eta)A(n)}$. By (I4) the row sum in the weighted recursion is at most
$$
                  C' e^{-\eta t n^2}\sum_{j\in\mathbb Z}
                                           e^{-\eta a|j|^s}.
$$
It is below one at all sufficiently large frequencies. At the remaining finitely many frequencies, normalized Fourier coefficients are bounded by one by positivity and integral normalization. Starting at the empty suffix, induction bounds every weighted normalized column by a common constant. Passing from cylinder averages to essential suprema proves (I7). No truncation of the alphabet and no multiplication beyond a single reading at each tick are involved.

## 5. Exact equivalents, including positive mixtures

Take a rectangular torus with $d$ independent coordinates, one copy of this construction on each, allowing $t_i,a_i>0$ but a common exponent $s$. Use the product alphabet, meaning a single finite likelihood tuple given by products of the component likelihoods. Its span permits component statistics at the same tick, including blanks in any subset. Write $p=(p_i)\in\mathbb Z^d$ and
$$
       A_*(p)=\sum_i A_i(p_i),\qquad
       V=\operatorname{vol}\left\{x:\sum_i c_i|x_i|^h\le1\right\}
        =\frac{2^d\Gamma(1+1/h)^d}{\Gamma(1+d/h)}
                                      \prod_i c_i^{-1/h}.
$$
The volume identity follows by integrating the exponential of the negative defining function both radially and as a product. Lattice counting gives $\#\{A_*\le R\}\sim V R^{d/h}$ by (I1)–(I2) and rescaling; the unit level surface has measure zero. A bounded region of small indices contributes a lower-order error in each coordinate since $\big|A_i(n)-c_i|n|^h\big|\le\epsilon |n|^h+C_\epsilon$.

Let $D=B^*B$ be the density operator between the two strict halves of the observation sequence with the present omitted, the convention in PC. Then
$$
                \#\{\lambda_j(D)\ge e^{-u}\}
                      \sim V (u/2)^{d/h}.                       \tag{I8}
$$
The same equivalent holds for the least signed separated rank in total variation or uniform essential error and for the least number of positive mixture components with conditionally independent **identical** halves and the original marginal law. A common matching stationary hidden law necessarily satisfies $\liminf_{u\to\infty}N_\pi(e^{-u})/u^{d/h}\ge V2^{-d/h}$.

For the upper bound (I7) tensorizes, since the component processes are independent. Expanding the conditional density in Fourier characters gives an absolutely uniformly convergent series in essential norm. Truncating the corresponding two-half expansion at $A_*\le(1+\epsilon)u/2$ has error $o(e^{-u})$ by (I7) with sufficiently small $\eta$. Real sine and cosine pairs use exactly the lattice count. For the positive version the low continuous hidden-coordinate expansion has a uniform positive lower bound by the first heat step and absolute uniform convergence. Thus the fixed low quadrature and centered high Fourier frame in [PP](predict.md) give a positive mixture at this truncation rank plus a fixed constant, preserving the marginals.

For the lower bound, take the individual projected inverse tests of §3 through the largest needed index in each coordinate and multiply them across coordinates. For every frequency on the smaller action ball $A_*\le(1-\epsilon)u/2$, the new statistic projects under $B$ to the prescribed character on the whole bounding box and costs at most $\exp[A_*(p)+o(u)]$ in supremum, uniformly over that ball. It was important in §3 to have the entrywise rather than just maximum action cost. These are bounded cylinder functions of length $O(u^{(1-\gamma)/h})$. Their joint test Gram matrix dominates identity by orthogonal projection, so an operator-norm or total-variation perturbation at most $e^{-u}$ keeps it full rank, as in [BP §6](check-predict.md). Total variation allows singular factors in the approximant. Let $\epsilon\downarrow0$. The stationary bound follows by truncating the conditional mixture on the hidden site.

Changing the gap between the two halves to any fixed positive duration has the same leading constant. In one coordinate this changes the initial output heat exponent $t$ to another fixed positive number $t'$. It multiplies each normalized Fourier coefficient by $e^{(t-t')n^2}$ and requires the reciprocal correction on the projected inverse. These costs are $e^{o(A(n))}$ since $h>2$. The identities on finite projections do not require backward heat on arbitrary vectors. This contrasts with the gap dependence at quadratic order in [BP §10](check-predict.md).

Finally the same proof with different $s_i>2$ gives power $\sum_i 1/h_i$ with $h_i=3-2/s_i$ and volume of $\{\sum c_i |x_i|^{h_i}\le1\}$. The lattice scaling then uses a different power on each axis. This is a smooth-dimensional result at the original tick. The observed alphabet includes all first characters in its span, so separates the whole torus and forces least smooth dimension $d$ by [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md).


## 6. Generic exponential spatial growth and the time quantifier

There is a stronger simultaneous spatial conclusion than the earlier prescribed subexponential envelopes of [G](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md). It uses the two-ended estimate [BJ–BV and BR](check-binary.md) and the metric-uniform random probes of [IH §9](infinite-hankel.md). It is a **different genericity question** from the specific ultrarapid coefficients of §§1–5.

On the fixed flat torus let $b\ge2$ denote the number of categories. With $K=K_{Q,t}$, let $\Lambda_N$ be the Hilbert–Schmidt cyclic norm of the symmetric transfer word space through length $N$ in [BV](check-binary.md). For a single binary probability $p$, the two generating operators span $K$ and $K^{1/2}M_p K^{1/2}$. In any of the strictly interior $C^r$, smooth, finite-strip or entire topologies of G, a residual set of tuples satisfies
$$
      \limsup_{N\to\infty}\ \inf_{(Q,t)\in\mathcal K}
              \frac{\log\Lambda_N}{N}=\tfrac12\log b            \tag{I9}
$$
for every nonempty compact parameter family of positive forms and positive ticks. We can impose at the same time full reach for every pair. Thus every stationary directed realization under the concentration assumption of G satisfies $\limsup N^{-1}\log V(N)\ge(\log b)/2$ at each such pair. In a stationary reversible state-emitting realization **every positive-mass site's** forward balls have upper exponential rate at least $\log b$, with no concentration assumption.

For the probability-one analytic and entire probes in IH §9, already with any fixed smooth deterministic background allowed there, **liminf** at every positive tick and every flat form has the corresponding lower bounds, on the same probability-one event. This assertion is about the specified random perturbations. It is not a Baire-category liminf statement. The sharp letters-in-words bounds do not assert that a chain at these lower rates exists.

### 6.1. Uniform witnesses

Here are details of the quantifiers and the reversible strengthening. Work first at a sensor with the simultaneous multiplication and full-reach conclusions of IH §9, taking no adversarial extra tail. For every fixed $\rho>b^{-1/d}$ sufficiently close to this endpoint, the one-sided annular estimates of [BP §3](check-predict.md) have cost $\exp(O(R^\nu))$ with $\nu<2$, uniformly on each compact parameter family for the input radius $\rho R$ and outer radius $R$. Indeed IH §9 takes the union over the polynomially many ellipsoid projection pairs **before** choosing a Gaussian realization. With any fixed dimension slack the net estimate has the required subquadratic exponent. Countably many choices of slack and compact exhaustions suffice. All subsequent spectral recursions are deterministic.

The fixed-ratio versions of BP and BJ therefore apply. To check the simultaneous two-ended initialization explicitly, the symmetric full-endpoint words span a dense linear subspace of Hilbert–Schmidt operators at each parameter: use density of the columns and a long central blank to approximate their outer products as in [BO](check-binary.md). On the initial bounded parameter and radius interval all the required joint spectral projections fit in a common finite tensor-product Fourier cube. Approximate each coordinate of the **whole cube** to sufficiently small Hilbert–Schmidt error. The word operators are continuous in the parameters in this norm, by the uniform Gaussian tail at the endpoints. The same approximation persists locally. Pass to finitely many neighborhoods, and restrict to each desired projection, correcting its finite matrix by a geometric series. This allows an arbitrary fixed starting accuracy uniformly, despite changes of spectral multiplicity. The rectangular elimination in BJ for a fixed ratio uses a fixed finite number of rectangles, and the heat gap beats its subquadratic cost uniformly. Thus for each $1<\kappa<b^{1/d}$ sufficiently close to the endpoint,
$$
           \inf_{\mathcal K}\Lambda_N\ge c_{\mathcal K,\kappa}
                                             \kappa^{dN/2}       \tag{I10}
$$
for all sufficiently large $N$, by the square of unit matrix elements inside the joint ball. The constant may depend on the tuple. The upper bound $\Lambda_N\le C_b b^{N/2}$ is just the Hilbert–Schmidt dimension estimate. This proves the probability-one assertion for the cyclic norm.

For the one-ended alternative use a fixed real Fourier orthonormal basis $(u_j)$ and the weakly compact sets
$$
         W_{j,l}=\{v:\|v\|_2\le1,\ |\langle u_j,v\rangle|\ge1/l\}
                             \qquad(l\ge1).
$$
These cover the unit sphere as $j,l$ vary. For each $v$ in such a set, the span of words in $M_i K$ applied to $v$ is dense. Indeed the closed span reduces $K$, hence is invariant under each $M_i$ by density of the restricted heat range, and reduces them by self-adjointness. Its projection carries the simple constant eigenvector to itself or zero. Since the unit is cyclic, the latter case would make the nonzero span zero. Apply the same initial cube argument to the columns $K W v$ for these words $W$. They vary continuously **in norm** on $\mathcal K\times W_{j,l}$, because each input first passes through a compact heat operator varying continuously in operator norm. Thus initialization is uniform on the product. The one-sided BP recursion adds one letter per fixed ratio, so uniformly there,
$$
   \dim\operatorname{span}\{(M_{i_1}K)\cdots(M_{i_a}K)v:
                             1\le a\le N\}
               \ge c_{\mathcal K,j,l,\kappa}\kappa^{d N} .      \tag{I11}
$$
The omission of the empty word costs at most one dimension. This argument uses $K$ only in the intrinsic smooth model, with no fractional clock in the observed schedule.

### 6.2. Category and passage to hidden sites

For fixed $N$ the strict lower tests on (I10) and (I11), including infima on the indicated compact sets, are open in the uniform sensor topology. For (I10) use the lower semicontinuity of the cyclic norm under passage to larger word spans, as checked in [G §1.1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md). For (I11) independence of any fixed finite list is open by its Gram determinant, using the continuity in §6.1 even at weak input vectors. The set where the minimum exceeds a fixed threshold is open by compactness. For any $\epsilon>0$ and prescribed starting length, require both tests to pass at some common larger $N$, with lower bounds $e^{((\log b)/2-\epsilon)N}$ and $e^{(\log b-\epsilon)N}$ respectively. These conditions are dense by the simultaneous witnesses just proved. Indeed finite trigonometric polynomials are dense on the indicated spaces, and the Gaussian probes with exponent $1<\nu<2$ are entire and can be made arbitrarily small in the finitely many specified seminorms. Alternatively use the smooth background itself wherever IH §9 allows. Strict inequalities in the probability alphabet are preserved by small perturbations and the blank remains the sum of the likelihoods.

Intersect over reciprocal integer slacks, starting lengths, compact exhaustions and all $j,l$. The simultaneous full-reach requirement is also residual: impose, for each Fourier basis vector and reciprocal integer tolerance, approximation by word columns at each parameter in the compact set. These are open by a finite subcover and dense by the same witnesses. One can further intersect with the residual oscillation theorem [IH §11](infinite-hankel.md). Thus upper exponential spatial rates can coexist with predictive powers oscillating between both endpoint exponents, on the very same binary sensor and simultaneously at every flat metric and positive tick.

For directed chains under the stationary concentration condition use the cyclic cut $\Lambda_N\le V(N)$ of [CE1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-exponential.md). For reversible chains let $r_x$ be the density of the conditional future at hidden site $x$ relative to the common observed future probability. The Gram identity for the two halves gives $r_x=B^* v$ for a nonzero $v$ by the isometry of [BR](check-binary.md); normalize it into one $W_{j,l}$. The observable operation $h(y)\mapsto\Pr\{i\mid y\}h(iy)$ carries $B^*v$ to $B^*M_i K v$ and carries each $r_x$ to a linear combination of one-step successor densities, or to their closed span. The injective $B^*$ preserves the rank in (I11). Therefore the ball at $x$ has at least that cardinality, with the conclusion immediate if the ball is infinite. The same conclusion holds in the directed case when a finite linear combination of conditional rows belongs nontrivially to the range of $B^*$, using the union of the corresponding finitely many balls. Thus the different orders of the quantifiers on parameters, lengths and sites do not require intersecting uncountably many probability-one or residual events.

## 7. A single binary likelihood also gives every intermediate power on the circle

Parity separation in §2 supplied the exact leading coefficient. The **power itself**, with two-sided positive constants, survives for one scalar via a different construction. Fix $s>2$, $t>0$ and $a>0$. Draw a real scalar $f$ with independent standard real Gaussian sine and cosine coordinates multiplied at frequency $j\ge1$ by $e^{-a j^s}$. Almost surely the scalar is entire; convert it by any nonconstant affine map to a binary probability. Then the same two-half eigenvalue count and signed and positive rank counts satisfy
$$
                         N(e^{-u})\asymp u^{1/h},
                \qquad h=3-2/s.                                 \tag{I12}
$$
The assertion is simultaneous for a countable list of prescribed clocks by intersection. The earlier explicit multicategory experiment admits arbitrary positive clocks simultaneously. Here no sharp binary leading coefficient is claimed.

The upper bound follows from §4 for any fixed $0<a'<a$ in place of $a$, since almost surely the Fourier coefficients are $O(e^{-a' |j|^s})$. In particular the normalized half densities obey the required uniform summability and positive quadrature approximation even though their single-letter span is much smaller. We give details of the lower bound to explain why it does not require a separate parity observation.

### 7.1. A family of planted finite columns

For a bounded real scalar $v$, use words in the two formal symbols $1,v$; every occurrence acts on hidden columns by $K$ followed in operator notation by multiplication, namely $K M_1$ or $K M_v$. Length $m$ will always allow blank padding at the far end. This definition is polynomial in $v$ without requiring $v$ itself to be a probability.

For each sufficiently large integer $L$, there are real trigonometric polynomials
$$
              v_L=2\cos(Lx)+\epsilon P_{2L}g                     \tag{I13}
$$
with a single fixed zero-mean analytic $g$ and fixed $\epsilon>0$, such that $\epsilon\|P_{2L}g\|_\infty<1/10$ and the following holds. On every ball of integer radius $R\ge L$, the projected word columns for $v_L$ have a linear right inverse of length $O(\log L+R/L)$ and coefficient sum norm at most
$$
                         \exp[O(L^2+R^3/L)] .                    \tag{I14}
$$
Coefficient sum norm means the operator norm from unit $L^2$ inputs on the ball to the sum of absolute coefficients of the formal words.

First obtain the inverse through radius $L$. Draw $g$ in the analytic model of [BP §3](check-predict.md) with independent Gaussian Fourier coefficients and no deterministic part. Choose a fixed small $\epsilon>0$ and restrict to the positive-probability event that $\epsilon$ times its absolute Fourier sum is below $1/10$. Use fixed $0<\theta<1<\kappa$ with $\kappa<2\theta$. For $\kappa r\le L$, projection from frequencies through $\theta r$ to the annulus $(\theta r,\kappa r]$ through multiplication by $P_{2L}g$ has the same entries as for $g$, since products tested there use frequencies at most $(\kappa+\theta)r<2L$. The additional deterministic frequency $L$ has no effect unless $L\le(\kappa+\theta)r$. In that case, on each unit $r$-interval there are only $O(1+r)$ possibilities for $L$. The Gaussian small-ball proof of (BP4) is uniform in these deterministic translations, because only the maximum density bound on each fixed-vector image enters, and all operator norms are bounded on the chosen event. The extra polynomial factor in the net union is summable against the exponential failure bound. Thus almost surely on the event the same $e^{O(r)}$ annular inverse estimate works for all large $r$ and all $L\ge\kappa r$.

The fixed initial intervals in BP can be initialized uniformly as $L\to\infty$. Indeed $v_L$ converges weakly star in $L^\infty$ to $\epsilon g$. For any fixed word its full column converges in $L^2$ by induction: multiplication gives weak convergence using the preceding strong convergence and uniform bounds, then the compact heat gives strong convergence. The limiting scalar has dense word span almost surely by [BP §4](check-predict.md), unchanged by nonzero rescaling. Approximate a finite initial Fourier basis arbitrarily accurately, retain the same finite words and correct the finite projection for all sufficiently large $L$. As in BP use a single fixed radius interval for the initial step. Hence the recursion (BP6)–(BP8) gives at radius $L$ a projected right inverse of norm $e^{O(L^2)}$, length $O(\log L)$, and weighted leakage $\|(I-P_L)U_L K\|\le e^{-tL^2+O(L)}$ where $U_L$ is the unprojected column map after the inverse. This also holds in coefficient sum norm: each recursive prepending uses two formal letters, so the fixed extra factor per stage contributes only $e^{O(\log L)}$. We fix one realization $g$ having all these properties.

To clean the tail replace $U_L$ by $K^jU_L K^{-j}$ on the projected ball, where the leftmost power means $j$ extra blanks. Before this replacement its ordinary tail norm is at most $e^{O(L)}$. The ratio $e^{-t((L+1)^2-L^2)j}$ makes it arbitrarily small for a sufficiently large **fixed** $j$. The coefficient cost remains $e^{O(L^2)}$. At any integer radius $r\ge L$, the map
$$
                (x,y)\longmapsto P_{r+L}(x+v_L y),
                            \qquad x,y\in P_r L^2
$$
has a uniformly bounded right inverse. In fact for $2\cos(Lx)$ each positive outer frequency $r<p\le r+L$ is supplied by the distinct input $p-L>0$, and each negative one by $p+L<0$. The crossed shifts remain inside the inner ball. The perturbation is of norm below $1/10$, so first solve the outer equation and then subtract the inner component using $x$. Replacing each input by its actual column with sufficiently small ordinary tail is harmless by the same inverse perturbation argument. Use one new prepended letter or blank and multiply the target by $K^{-1}$ on its new ball as in BP. This produces the projected identity and ordinary tail bounded by $C e^{-t(2(r+L)+1)}$, using the unit lattice spacing in frequency. The coefficient multiplier is at most $C e^{t(r+L)^2}$. Iterate through the first radius at least $R$, restricting the final projection if necessary. The sum of costs gives (I14) and the asserted length.

### 7.2. Transfer to a single fixed Gaussian scalar

At integer $R$ take $L=\lfloor R^{2/s}\rfloor$, a common length $m=O(\log L+R/L)$ in §7.1, and $n=2R+1$ for the number of real Fourier coordinates. In the unscaled planted model the right inverse has norm $e^{O(R^h)}$. Multiply the $n$ unit target columns by that inverse. Expanding their projected determinant and bounding by the products of coefficient sums shows that **some** list of $n$ individual length-$m$ formal words has projected determinant of magnitude at least $e^{-O(nR^h)}$. The words constitute literal products of blanks and scalar occurrences. There is no sum over extra degrees in any one chosen word.

Let $\mathcal D_R(v)$ denote this determinant as a polynomial in a scalar function $v$, homogeneous of degree $d_R\le n m$ by column multilinearity. The Gaussian-coordinate vector of $v_L$ in the model of §7 is obtained by multiplying its finitely many Fourier coordinates by $e^{a j^s}$. Its Euclidean norm $B_L$ is at most $e^{O(L^s)}$ by its bandwidth and uniform norm bound. Decompose the actual draw into the standard normal component $z$ along that unit vector and an independent orthogonal remainder, keeping all higher frequencies in the remainder. Conditional on the remainder, the leading coefficient in $z$ is
$$
            \mathcal D_R(v_L) B_L^{-d_R},
       \qquad |\mathcal D_R(v_L)| B_L^{-d_R}
                                         \ge e^{-O(nR^h)}.
$$
Indeed $m L^s=O(R^h)$ for $s>2$. Outside the union of intervals of radius $e^{-R}$ about the real parts of its at most $d_R$ complex roots, the magnitude of the polynomial is at least this leading magnitude times $e^{-R d_R}$. The conditional probability of exclusion is at most $C d_R e^{-R}$, summable in $R$. Thus almost surely at every sufficiently large $R$ the actual draw gives $|\mathcal D_R(f)|\ge e^{-C nR^h}$. The proof uses no independence between radii. It also tolerates a fixed deterministic additive background with Fourier coefficients bounded by $O(e^{-a'|j|^s})$ for some $a'>0$.

After affine conversion to a binary mark each chosen formal product is a bounded cylinder statistic of norm at most $C_f^m$. In particular the projected column matrix has operator norm at most $\sqrt n C_f^m$. The determinant bound implies at least $\lfloor n/2\rfloor$ singular values of that matrix are at least $e^{-C'R^h}$ for a larger constant, since otherwise their product is too small. Taking an orthonormal set of the corresponding right singular directions gives this many bounded tests with joint Gram at least $e^{-2C'R^h}I$ and supremum at most $\sqrt n C_f^m$. As in §5, a total variation or operator perturbation of size $e^{-C''R^h}$ retains their rank for sufficiently large $C''$. This proves the lower bound in (I12), and also proves it on finite halves of length $O(u^{(1-2/s)/h})$.

The two constructions have different strengths. The parity experiment gives the coefficient in closed form with all positive ticks for one fixed explicit tuple. The random construction gives the true intermediate power for a **single binary** likelihood at a prescribed tick, without encoding a vector-valued reading inside it.

## 8. Binary intermediate powers on arbitrary flat tori

The binary proof can be made genuinely $d$-dimensional without independent component readings. Fix a positive definite form $Q$, an arbitrary positive tick $t$ and $s>2$. Give the independent real Fourier coordinates of one Gaussian scalar at lattice frequency $p$ standard deviation $\exp(-a|p|^s)$ in a fixed Euclidean norm. After affine conversion as in §7, almost surely
$$
             -\log\lambda_j(D)\asymp j^{h/d},\qquad
                      N(e^{-u})\asymp u^{d/h}.                   \tag{I15}
$$
Here $N$ may refer to either signed approximation task or to identical positive mixtures. Time and metric are fixed before the draw, with simultaneous validity for countably many prescribed choices. There is also simultaneous validity at almost every metric and time by Fubini. The **power** is sharp here, not an asserted exact coefficient. We use the directional separation device of [IH §10](infinite-hankel.md) with a growing jump and an initial filler.

For the upper estimate in the proof of (I7), use $A_*(p)=c|p|^h$ for sufficiently small $c>0$. The triangle inequality and convexity give
$$
        A_*(p)-A_*(p-j)\le ch |p|^{h-1}|j|
                           \le tQ(p)+a'|j|^s ,
$$
where $a'<a$ and the last step follows by optimizing in $|j|$ since $(h-1)s/(s-1)=2$. The same weighted recursion and summable Fourier tail prove the upper bound on counts.

For the lower bound, write $P_r$ for projection to $|p|_Q=\sqrt{Q(p)}\le r$. Replace (I13) by
$$
       v_L=\sum_{i=1}^d H^{1-i}(e_{Le_i}+e_{-Le_i})
                           +\epsilon P_{2C_0L}g,                  \tag{I16}
$$
with integer frequency vectors $Le_i$ on the coordinate axes. Fix $H>16d^2$, then a sufficiently large $C_0$ and a sufficiently small uniform bound on the absolute Fourier sum of $\epsilon g$. Here $g$ is one realization of the analytic BP probe. Exactly the inner-ball argument of §7.1 gives the inverse through radius $C_0 L$ with length $O(\log L)$ and coefficient sum cost $e^{O(L^2)}$, with the weighted tail bound (BP6) there. Indeed for each smaller target radius the products fit in the $2C_0 L$ ball. The deterministic shifts have uniformly bounded operator norm and cannot affect the projection pairs at radius $r$ unless $L=O_Q(r)$. The number of extra possibilities to include in the Gaussian union bound is therefore polynomial. At fixed initial radii the high shifts converge weakly star to zero and the limiting analytic probe has full reach. As before these conditions can be imposed simultaneously for all sufficiently large integers $L$.

For every $R\ge C_0 L$ the map
$$
               (z,u)\longmapsto P_R(z+v_L u),\qquad
                        z,u\in P_{R-2\delta L}L^2
$$
has a right inverse bounded independently of $R,L$, for a fixed sufficiently small $\delta>0$. To verify this ignore the $\epsilon g$ term first. At a shell label $p$ with $R-2\delta L<|p|_Q\le R$ use $d_p(v)=p^\top Qv/|p|_Q$. Since $\max_i|d_p(Le_i)|\ge c_Q L$, the successive maxima over $1\le j\le i$ increase by at least $c_Q L/d$ at some index $i$. Choose such an index and orient its shift $w=\pm Le_i$ to have the positive maximal velocity so obtained. The proposed preimage is $H^{i-1}e_{p-w}$. For shifts $z$ that are a sum of at most two signed coordinate jumps,
$$
                |p+z|_Q=|p|_Q+d_p(z)+O_Q(L^2/R).
$$
Choose $\delta\ll c_Q/d$ and then $C_0$ large. The input is in the inner ball. After multiplication the selected term gives the desired shell label, while all earlier shifts in either orientation and the opposite shift at that index land in the inner ball. The shell error from later shifts has norm at most $4d^2/H$ since every pair of assigned and later shifts is a restricted translation with coefficient at most $1/H$. This proves invertibility on the shell. The summed input map is bounded by $2d H^{d-1}$ and the low part is canceled by the independent $z$ input. Thus a sufficiently small uniform perturbation by the last term in (I16) is harmless.

Advance the radius by $\delta L$ per step. The old inverse is needed only on a ball $\delta L$ inside its boundary. By (BP6) its ordinary tail there at the first stage is $\exp[-c L^2+O(L)]$. At subsequent stages the corrected multiplier inverse has uniformly bounded norm and the weighted tail at the new radius $R$ is at most $C e^{-t R^2}$ by (BP8). Hence ordinary tail on the input needed at the next stage is at most $C e^{-t(R^2-(R-\delta L)^2)}$. This closes the recursion despite possible near-collisions of energies on oblique tori. The length and log cost through any final larger radius obey (I14).

Finally $n=\operatorname{rank}P_R\asymp R^d$, and $L=\lfloor R^{2/s}\rfloor$ goes to infinity with $C_0L=o(R)$. The Euclidean Fourier radius of (I16) is $O(L)$, so normalizing the planted direction to unit standard Gaussian coordinate norm still costs only $\exp(O(L^s))$. The determinant proof in §7.2 carries over unchanged at integer $R$ with $d_R=O(n(\log L+R/L))$. Its bad probabilities are summable. At least a constant times $R^d$ test directions have joint Gram bounded below by $\exp(-C R^h)$. Varying $R$ proves (I15) and the finite-length lower tests of order $O(u^{(1-2/s)/h})$ per half. This also proves full smooth dimension $d$ independently by the almost-sure full-rank jet and absence-of-symmetry argument in [BP §4](check-predict.md), which uses only positive Gaussian variance in every frequency and analyticity.

## 9. An explicit entire binary scalar at **every** positive tick

There is a deterministic binary alternative to the planted argument on the circle. Keep $s>2$ and $a>0$, and take
$$
          f(x)=\sum_{j\ne0}\omega_j e^{-a|j|^s} e^{ijx},
       \qquad \omega_2=i,\quad\omega_{-2}=-i,\quad
             \omega_j=1\ \text{otherwise}.                       \tag{I17}
$$
Use any fixed nonconstant affine conversion to a binary likelihood. At every $t>0$ this one sensor gives
$$
               -\log\lambda_j(D)\asymp j^h,\qquad
                         N(e^{-u})\asymp u^{1/h}.                \tag{I18}
$$
The estimates are true in the senses of §§5–7. Here is also a bound on the leading coefficient. With $c$ from §1 and $C_*=ch\,2^{-(s-1)/s}$,
$$
 \frac{2}{(2C_*)^{1/h}}\le
       \liminf_{u\to\infty}\frac{N(e^{-u})}{u^{1/h}}
       \le\limsup_{u\to\infty}\frac{N(e^{-u})}{u^{1/h}}
                                     \le\frac{2}{(2c)^{1/h}} .  \tag{I19}
$$
This does not identify the exact single-scalar coefficient. It gives the true intermediate power simultaneously in the clock with no exceptional parameters, no parity channels and no randomness in the sensor.

**Changing the exponential tilt.** Write $P_R$ for the Fourier projection through integer radius $R$. On Fourier coefficients use the norm
$$
                       \|z\|_\theta=\sum_p |z_p|e^{\theta|p|}.
$$
Choose a number $0<\beta<b/2^{1/s}$ and let $\lambda=as\beta^{s-1}$. At each sufficiently large $R$ choose
$$
                 \theta_R=\lambda R^{2-\gamma}+O(1)
$$
so the distance to all thresholds $b_j=a(j^s-(j-1)^s)$ is at least a fixed large $M$. This is possible since successive threshold distances tend to infinity. Let $L=L_R$ be the unique maximizer of $\theta_R j-a j^s$ on the nonnegative integers and put $F_R=\theta_R L-aL^s$. Then $L\sim\beta R^\gamma$, $L=o(R)$, and $F_R>0$ eventually. At the next radius $R'=R+L$,
$$
                0<\theta_{R'}-\theta_R
                \sim \lambda(2-\gamma)\beta R < t R' ,          \tag{I20}
$$
where the strict slack follows from $\lambda(2-\gamma)\beta=2a(s-1)\beta^s<t$. Only this increasing sequence of radii is needed, since $R'/R\to1$.

On the weighted space $e^{-F_R} M_f$ has norm at most $2+4\sum_{k\ge1}e^{-Mk}$ by the triangle inequality and the distance to the thresholds. On positive input indices the outward shift by $L$ is an isometry in the weighted norm, including its coefficient and phase. On negative indices the outward shift by $-L$ has the same property. On all nonzero indices together these shifts map exactly onto the indices with magnitude greater than $L$. The opposite jump of length $L$ contributes in norm at most $e^{-2\theta_R}$ on this domain, since $|p\mp L|-|p|-L\le-2$ for nonzero $p$ and the inward sign. All remaining increments have total normalized norm at most $2\sum_{k\ge1}e^{-Mk}$ by the monotone consecutive slopes. Hence this normalized multiplication is arbitrarily close in operator norm, on the nonzero inputs, to the indicated outward shift, by fixing $M$ large and starting sufficiently late.

**Projected inverses.** Let $G_R$ be a finite-cylinder map on the ball, $U_R=B G_R$, with $P_R U_R=I$ and $\|(U_R-I)|_{P_R}\|_{\theta_R\to\theta_R}\le\epsilon$ for a fixed small $\epsilon>0$. This can be initialized on one fixed large ball. Indeed the mark has full reached space at every positive time. Its first harmonic excludes nontrivial periods and fixes the only possible reflection center modulo a half-turn, while the imaginary second harmonic excludes that reflection. Apply [Q](quotient.md) since the nonconstant analytic scalar has nonzero derivative on a dense open set. Approximate the finite list of columns $K^{-1}e_p$ in $L^2$ by finite word columns, and prepend a blank. The fixed $K$ is bounded from $L^2$ to the chosen weighted norm by Gaussian decay, so the approximation is arbitrarily accurate there. Invert the finite projection to start the induction.

At the next stage use the map
$$
           V_R(z,w)=U_R z+e^{-F_R}f U_R w,
         \qquad |p|\le L\text{ on }z,\quad 1\le|p|\le R
                                                 \text{ on }w .
$$
Give the direct sum its sum norm with tilt $\theta_R$. The first part of this proof shows $P_{R'}V_R$ differs from an isometric isomorphism by less than $1/2$ when $\epsilon$ is small. It has a right inverse $J_R$ of norm at most two and $V_R$ has uniformly bounded norm. Define
$$
                       U_{R'}=K V_R J_R K^{-1}
$$
on the new target. This is a cylinder column map obtained by one more blank or scalar slot, and projects exactly to identity. Put $\Delta=\theta_{R'}-\theta_R$. The norm change on the outside tail is bounded by a fixed constant times
$$
      \max_{n>R'} e^{-tn^2+\Delta n}
                    \max_{0\le j\le R'} e^{tj^2-\Delta j}
                \le e^{-t(2R'+1)+\Delta}\le e^{-tR'} .
$$
Indeed the second maximum occurs at $R'$ by (I20), the first at $R'+1$. This proves the required small tail in the **new** tilt, closing the induction.

**Cost.** Set $D_R=e^{\theta_R R}\|G_R\|_{\theta_R\to\infty}$. This bounds the unweighted sum-norm cost. The implementation of $V_R$ uses a fixed letter conversion and $e^{-F_R}\le1$. Hence
$$
                  \log D_{R'}\le\log D_R+
                                  t(R')^2+\theta_R L+O(1).
$$
In fact the loss for the input inverse heat and change of tilt is exactly the second maximum in the preceding display. The ratio of the added cost to $(R')^h-R^h$ tends to $(t/\beta+\lambda)/h$ by $L\sim\beta R^\gamma$. Summing and then taking $\beta\uparrow b/2^{1/s}$ gives the upper cost coefficient $C_*$. The number of slots is $O(R^{1-\gamma})$ by the radius growth. For any intermediate cutoff restrict from the next available ball, whose relative overshoot tends to zero. The joint Gram argument of §5 gives the lower bound of (I19). Equation (I7), valid for the coefficients of (I17), gives the upper bound. This proves (I18)–(I19).

In particular one can also use ordinary independent binary channels, a single joint alphabet of size $2^d$, to give the intermediate power $d/h$ at **all** positive ticks on a rectangular $d$-torus. The half operators tensorize, and a rectangular box of coordinate counts $\asymp u^{1/h}$ gives the lower estimate after reducing the common constant. The action upper bound applies to the full product. This version and §8 treat different requirements on the alphabet.


## 10. Sharp stationary and one-record costs in the intermediate regime

The action in (I8) has a stationary meaning in addition to its meaning for one cut. Use the exact coefficient example of §§2–5 and put $r=d/h$, $C=2V^{-1/r}$. The following also holds for [PC](predict.md), taking $r=k/3$ and $C=2tV^{-1/r}$ with its unit-action volume and effective dimension $k$. In that case work on the effective torus. Use the transition-emission convention of [BP §11](check-predict.md), in which the next site and emitted letter are sampled jointly by a time-homogeneous kernel.

* The smallest possible **uniform next-letter error** over all histories for an $m$-state transition-emitting approximation is $\exp[-(C+o(1))m^{1/r}]$. The upper construction is stationary with letterwise detailed balance.
* The least length $N_m$ of one uninterrupted record permitting both errors at most $1/3$ in a test of the known law against all such $m$-state models satisfies
$$
                           \log N_m\sim 2C m^{1/r}.              \tag{I20a}
$$
   Initial distributions of the alternatives are unrestricted.

The same assertions with $\Theta(m^h)$ in the negative logarithm of the error and in the logarithm of the testing length hold for the explicit circle sensor of §9. For a strictly interior encoding of that binary sensor these orders also hold for ordinary state-emitting alternatives and reversible stationary approximants. No sharp constant is asserted for that last binary case.

Here is a verification of the hypotheses needed from BP, with the different scales made explicit. Work with the half-step $H=K^{1/2}$, $T_i=H M_i H$, word products $T_w$, and $p(w)=\langle1,T_w1\rangle$. Take the orthogonal projection $P$ onto the Fourier ball of **action** at most $R$, with $Q=I-P$. Include $t$ in the action in PC. The radius is chosen so the rank of the ball is $(1-o(1))m$ on the lower side. Thus $2R=(C+o(1))m^{1/r}$. Integer jumps in the count are $o(m)$ by the lattice asymptotic. When accounting for the fixed or sublinear implantation overhead below, take the largest complete ball within the reduced state budget. In the binary case use the ordinary Fourier cutoff of rank $m+O(1)$ with $R\asymp m^h$ instead.

The pointwise estimates of §4 or PC give
$$
   \sup_w\frac{\|Q T_w1\|_2}{p(w)}\le e^{-(1-o(1))R},
              \qquad
                 \|H Q\|_{2\to\infty}\le e^{-c R^{2/h}} .       \tag{I21}
$$
For PC read $h=3$, and for the binary version take the action of (I1) at the corresponding cutoff. The initial half heat in $T_w1$ instead of a full step changes the Fourier estimates only by $e^{O(|p|^2)}$ at frequency $p$. This is lower order than the action. The second estimate uses $|p|\gtrsim R^{1/h}$ on the omitted set and the ordinary Gaussian tail. Both estimates hold independently of the word length.

Use the same positive head quadrature and bounded centered high Fourier frame as in [BP §11.2](check-predict.md), now with actual real Fourier coordinates rather than singular vectors. The kernel coefficients of $T_i$ are bounded by the product of the two half-heat multipliers, so absolute uniform convergence and uniform two-sided positivity hold at a fixed sufficiently long head. The resulting $m+O(1)$ transition-emitting states implement exactly the probabilities of words with $P$ inserted between each neighboring pair of operators. For the explicit strictly interior binary case [BP §12](check-predict.md) also applies: $H\operatorname{ran}P=\operatorname{ran}P$ and the low head may be the actual energy ball of frequency $\sqrt{C_*'\log m}$. The complement has operator norm at most $m^{-c C_*'}$ after heat. Thus the polynomial bound on row norms in that construction suffices, at $m+o(m)$ ordinary states.

For clarity, expanding an inserted projection as $I-Q$ gives two endpoint tails costing $e^{-2(1-o(1))R}$ together by (I21) and reversal. Each further insertion costs at most $e^{-2cR^{2/h}}$ because $T_w=H R_w H$ with $R_w$ positivity preserving and $\langle1,R_w1\rangle=p(w)$. Each cut costs a fixed additional factor by the positive one-step minorant. For all words of length $O(R)$ the sum of these relative errors is still at most $e^{-2(1-o(1))R}$, by a geometric series. Uniform exponential forgetting for both the continuum and the positive finite matrices, as in BP §11.3, reduces arbitrary pasts to sufficiently long multiples of $R$. This proves the upper bound on uniform next-letter error.

The adjacent split at two blocks of length $O(R^{(1-\gamma)/h})$ has variation separation from rank-$m$ tables at least $e^{-(2+o(1))R}$, choosing the comparison radius just **above** rank $m$ with a vanishing relative slack; for PC use length $O_\epsilon(R^{1/3})$ with any fixed slack and then let that slack tend to zero. Indeed the initial endpoint normalization changes by only $e^{o(R)}$ as in §5. In the binary version use the corresponding $e^{-O(R)}$ lower estimates of §9. The number of observed cells in these finite tests is $e^{o(R)}$. The stationary and one-record converse arguments in BP §11.4 now apply directly. A uniform conditional probability error would accumulate at most linearly over the finite test, and the upper testing procedure compares the empirical matrix with rank $m$. Under an alternative its difference from the matrix obtained by using the future laws at its actual midpoint sites has expected variation at most the cell count divided by $2\sqrt n$ for $n$ disjoint pairs of blocks, by the martingale estimate. Under the target the original heat minorant gives the same bound up to a constant. Conversely the positive stationary approximation gives relative entropy at most the record length times $e^{-(4-o(1))R}$ by the conditional chain rule. This proves (I20a), including the stated changes of constants for the binary case.
