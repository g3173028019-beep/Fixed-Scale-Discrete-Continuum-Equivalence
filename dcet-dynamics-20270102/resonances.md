# Rank-three resonances and the distinction between state and scalar data

At the explicit critical rank-three resonances, the two state
pieces meet at exactly one point. That point has a Cantor
fiber, and the state support is a dendrite with a dense set of
points of infinite order. **The actual scalar still obeys the
ordinary arcsine law and has an almost sure inverse.** The
worst-case entropy identity is false. The replacement proof
uses a one-sided endpoint test and an angular probability
cost for long junction runs (§§8–9). Section 10 produces
arbitrarily long return words, including examples with no
visible transition in the moment spectrum.

For a different question about smooth sensors, §6 detects
infinite mixed-gap placement dimension using three pressure
statistics in a specified analytic tail cone. Section 7
proves why such a finite protocol fails without an additional
restriction on the tails. It allows adaptive tests from any
given countable analytic library.

The state in the three-dimensional sector of
[the rank-three chapter](check-universal.md) can carry multiple
histories even when no two word matrices agree. We classify
the positive-entropy state-collapse mechanism under an
exponential separation hypothesis which holds, in particular,
for algebraic letters. The theorem does not require a critical
entropy equality. This distinction is useful because the
arithmetic nature of a point on that equality curve is itself
unknown.

Use the three-state parameters there and the projective maps
\(L_i\), \(i=\pm\), on a small invariant ball \(D\) in the
state plane. Allow a fixed slightly larger ball \(D'\), on
which the same contraction, inverse Lipschitz and secant
bounds hold. The compact state set is \(K=V(\Sigma)\subset D\).
For a word \(w\), the newest sign is on the left and
\(V(wz)=L_w(V(z))\). Two words are called incomparable
when neither is a prefix of the other.

## 1. Exact loop criterion

A **state loop at \(x\)** is a nonempty word \(w\) with
\(L_w(x)=x\). For two words \(u,v\) of the same length \(l\),
different at both ends and with \(l\) sufficiently large, there
is at most one state \(z\in D'\) satisfying
\[
                             L_u(z)=L_v(z),                     \tag{RS1}
\]
by (R5). Let \(\mathcal A_n\) be the finite set of all
\(L_w(z)\) with \(|w|\le n\) and \(z\) of the form (RS1)
with \(l\le n\). Only lengths above the fixed threshold of
(R5) are included. The separation hypothesis is that for some
finite \(C\), distinct members of \(\mathcal A_n\) are
at least \(e^{-Cn}\) apart. Equal points are allowed, and
there is no requirement of separation for the whole attractor.

**Theorem RL.** Under this hypothesis the following statements
are equivalent.

1. An ergodic stationary input of positive entropy has its
   present predictive state determined almost surely by its
   entire preceding past.
2. There is such an input with a finite set of possible states.
3. Two incomparable state loops occur at a single point of \(K\).
4. Two distinct equal-length words induce state loops at a
   common point of \(K\).

In fact **every** input in item 1 then has countably supported
state law. With algebraic entries of the projective matrices
the separation hypothesis is automatic. In the weak tridiagonal
family where the entropy argument of
[§3 of the rank-three chapter](check-universal.md) applies,
this also classifies failure of the all-input formula
\(H(z_0\mid p,T_p(z))=(h-\chi_1)_+\). The formula refers
to each test input's own stationary past and entropy.

The proof upgrades small state entropy into superexponential
incidence on a single path at **every sufficiently large depth**.
An estimate merely in probability along a subsequence would not
let us compare consecutive approximating intersection points.

### A state cell along deterministic translates

Take an input as in item 1 on the two-sided shift. Write
\(U_j=V(z_j z_{j+1}\ldots)\) and
\(\mathcal P_j=\sigma(z_i:i<j)\), so \(U_j\) is
\(\mathcal P_j\)-measurable by stationarity. Fix any \(A>0\).
Put \(C_n=[U_n]_{e^{-An}}\), the cell in a regular square
partition of the plane, and let \(B_n\) be the block starting
at \(n\) of length \(m=\lceil C_A n\rceil\), with \(C_A\)
large enough that a word of this length fixes the state
up to diameter \(e^{-An}\). All probabilities of random
variables below are at the sampled values. We claim
\[
      -\log\Pr(C_n)=o(n),\qquad
      -\log\Pr(C_n\mid\mathcal P_j)=o(n)                        \tag{RS2}
\]
almost surely for every prescribed choice \(0\le j=j_n\le n\)
needed below.

First \(-\log\Pr(B_n\mid\mathcal P_n)=mh+o(n)\) almost
surely by subtracting the two cumulative ergodic information
sums. The unconditional moving block has the same rate:
the pointwise log likelihood ratio of conditional to
unconditional block probability is bounded below by
\(-o(n)\) almost surely, by the exponential lower-tail
test. Write \(Z_n=z_0\cdots z_{n-1}\).
For the moving block itself a direct code upper bound is
as follows. Fix a finite memory depth \(k\) and predict
each successive letter by a positive regularization of its
stationary \(k\)-past probabilities, with arbitrary initial
padding. Its probability \(Q(B_n)\) has negative log rate
equal to its mean log loss up to \(o(n)\), by subtracting
the two deterministic partial sums. The expected likelihood
ratio \(Q(B_n)/\Pr(B_n)\) is at most one, so
\(-\log\Pr(B_n)\le-\log Q(B_n)+o(n)\) almost surely.
Take countably many regularizations and let \(k\to\infty\).
This proves the upper bound. Together with the conditional
lower-tail comparison this yields
\[
          \log\frac{\Pr(B_n\mid\mathcal P_n)}{\Pr(B_n)}
                                      =o(n)\quad\text{a.s.}
\]

Because \(C_n\) is measurable from \(\mathcal P_n\),
\[
  \log\frac{\Pr(B_n\mid\mathcal P_n)}{\Pr(B_n)}
   =\log\frac{\Pr(B_n\mid\mathcal P_n)}{\Pr(B_n\mid C_n)}
       +\log\frac{\Pr(C_n\mid B_n)}{\Pr(C_n)} .
\]
The first term is at least \(-o(n)\) almost surely by
the same exponential likelihood test: the expectation of
the reciprocal ratio is at most one. Given \(B_n\), at most
a bounded number of values of \(C_n\) are possible, so
\(-\log\Pr(C_n\mid B_n)=o(n)\) almost surely by summation.
This proves the first assertion of (RS2). The second follows
from the reciprocal-ratio test for the cell conditional on
\(\mathcal P_j\). Every invocation of that test uses
threshold \(\exp(c n)\) with fixed \(c>0\), followed by
Borel–Cantelli and then \(c\downarrow0\).

### Exponentially close exact intersections

Put \(j=\lfloor n/4\rfloor\). Given
\((\mathcal P_0,C_n)\), both the actual initial \(j\)-block
and the actual final \(j\)-block of \(Z_n\) have probability
at most \(e^{-c n}\) eventually almost surely, for some \(c>0\).
Indeed before conditioning on \(C_n\) this bound for the
first block follows by the ergodic theorem. The bound for the
last block holds with its full preceding past by the same
difference of partial sums. Removing the intervening signs
from that conditioning can increase the sampled block
probability only by a subexponential factor almost surely, by
the reciprocal-ratio test. Finally supplying \(C_n\) costs at
most \(1/\Pr(C_n\mid\mathcal P_0)\), handled by (RS2).

Thus for almost every sample and every sufficiently large \(n\),
there is a second length-\(n\) word agreeing in its initial
state \(U_0\), with its terminal state in the same \(C_n\),
and differing within **each** of the initial and final
\(j\)-blocks. Indeed the two matching events have summed
conditional probability strictly below one. Use the conditional
measure given \(\mathcal P_0,C_n\), under which the common
initial state is fixed. This countable sequence of choices
can be made within all required full-measure conditions.

Write the two words as \(buc,bvc\), removing their longest
common prefix and suffix. Then \(l=|u|=|v|\ge n/2\), the
two central words differ at both ends, and \(y=L_c(U_n)\)
satisfies
\[
              \|L_u(y)-L_v(y)\|\le C_1^n e^{-An}.
\]
Indeed invert \(L_b\) and use contraction on the terminal
distance bounded by the mesh diagonal. The map
\(F=L_u-L_v\) obeys
\(\|(DF(y))^{-1}\|\le C_2^n\) by differentiation of (R5).
Its second derivatives are bounded by \(C_2^n\) after
increasing \(C_2\), by the chain rule on the invariant ball.
All orbit points lie a fixed positive distance from the
boundary of \(D'\). Take \(A\) sufficiently large.
On the ball of radius \(2(C_1 C_2)^n e^{-An}\) about \(y\)
the map \(z\mapsto z-DF(y)^{-1}F(z)\) has Lipschitz constant
at most \(1/2\) and preserves the ball. Thus it gives a
genuine solution \(y_n^*\) of (RS1). The word \(bu\) maps
this point to \(x_n^*\in\mathcal A_n\) with
\[
                     \|U_0-x_n^*\|\le C_3^n e^{-An}.           \tag{RS3}
\]
Here all \(C_i\) are independent of \(A\).
This also proves an unconditional necessary condition without
separation: almost every state of such a positive-entropy
collapse is approximated by the finite intersection sets at
every prescribed exponential speed, eventually at all depths.

Under exponential separation choose \(A>C+\log C_3+2\),
also meeting the preceding contraction condition. By nesting
\(\mathcal A_n\subset\mathcal A_{n+1}\) and (RS3), consecutive
approximants must coincide eventually. Thus \(U_0\) lies in
their countable union almost surely.

### Countable states and algebraic separation

Since \(H(z_0\mid U_0)\ge H(z_0\mid\mathcal P_0)>0\)
in item 1, some state atom \(x\) supports both initial
digits with positive probability. Almost every sample in
either branch returns to this positive-measure state by
recurrence. The two return words are loops beginning with
different digits, proving 3. From two incomparable loops
\(u,v\), take \(uv,vu\) for item 4. Conversely concatenate
independent equiprobable choices of the two distinct equal
length words, then randomize the origin modulo their length.
The shift is ergodic, its entropy is \(\log2\) divided by that
length, and all states at the boundaries equal the common
fixed point by contraction. The state distribution thus has
finite support. For any stationary input with a finite state
law, \(H(Z_n\mid\mathcal P_0,U_0)\ge nh-H(U_0)\), and the
chain rule on the invertible branches makes the left side
\(nH(z_0\mid\mathcal P_0,U_0)\). Hence \(H(z_0\mid\mathcal P_0,U_0)=h\).
The state is independent of every finite future prefix given
the past, so is determined by the past since it is a function
of the future. This proves 2 implies 1. Such an input has
\(b=h>(h-\chi_1)_+\); the converse follows from
[the rank-three argument §3](check-universal.md).

If the entries of the letters are algebraic, put them and
those of their inverses in a fixed number field \(F\).
All entries of words and inverse words of length \(O(n)\)
have common denominators bounded by \(e^{O(n)}\) and, after
clearing denominators, are algebraic integers with all
conjugates bounded by \(e^{O(n)}\). This follows by using a
fixed denominator per letter and bounding matrix norms in
the finitely many embeddings. Each point (RS1) is an
eigenline of \(M_v^{-1}M_u\). Its eigenspace is one-dimensional:
a second eigenvector would give a projective arc of zeros,
contrary to the derivative lower bound in (R5).
This argument also applies on the boundary by continuity
from the interior for the derivative bound.
For the cleared matrix the eigenvalue is an algebraic integer
of degree at most three over \(F\); all its conjugates are
bounded by \(e^{O(n)}\) by the matrix norms. Two independent
rows of the eigenvalue equation give homogeneous coordinates
by their cross product. After multiplication by the word
for the point in \(\mathcal A_n\), these are still algebraic
integers of the same conjugate size bound up to changing the
constant. Normalize by the first coordinate.

For two such points a nonzero coordinate difference is a
quotient of algebraic integers with conjugate magnitudes at
most \(e^{O(n)}\), in an extension of degree at most nine
over \(F\). The numerator has norm an integer of absolute
value at least one; hence its magnitude in this embedding
is at least \(e^{-O(n)}\). The denominator upper bound
proves separation. This completes RL.

## 2. State ambiguity as an intrinsic dimension

In the weak rank-three experiment put
\[
  N_n^V(x)=\#\{w:|w|=n,\ x\in L_w(K)\},\qquad
  h_V=\lim_{n\to\infty}n^{-1}\log\max_{x\in K}N_n^V(x).
\]
Use the usual symbolic metric with cylinders of diameter
\(e^{-n}\). The transverse gap \(\chi_2>2\log2\) holds
uniformly over all ergodic inputs after decreasing strength,
since \(-\log s>2\log2\).

**Theorem RE.** One has
\[
 \begin{split}
 h_V&=\max_\omega H_\omega(z_0\mid\mathcal P_0,V)\\
    &=\max_{x\in K}\dim_H V^{-1}(x)
      =\max_{x\in K}\dim_A V^{-1}(x).                          \tag{RS4}
 \end{split}
\]
One can take the maximum over ergodic invariant laws. If
\(h_V>0\), some law attaining it has its state determined
by the past and entropy exactly \(h_V\). Under the separation
assumption of RL, a positive \(h_V\) is therefore equivalent
to two incomparable loops, with the exact formula
\[
    h_V=\sup_{x\in K}
       \inf\{u\ge0:\sum_{w\in\mathcal R(x)}
                                  e^{-u|w|}\le1\}.              \tag{RS5}
\]
Here \(\mathcal R(x)\) consists of nonempty first-return
words from \(x\) to \(x\): they have no proper nonempty
prefix returning to \(x\). Empty sums count as zero.

**Proof.** The maximum word counts are submultiplicative:
given a prefix, the next state is unique by invertibility.
This proves existence of the limit. It also bounds the
Assouad dimension by \(h_V\), by restarting inside any cylinder
and using \(\max_x N_n^V(x)\le C_\eta e^{n(h_V+\eta)}\).
For the variational formula at each \(n\) choose a maximizing
state and one code from each of the counted words. Give them
equal probability, fix one arbitrary common infinite past,
and average the resulting measures over the first \(n\) shifts.
Take a weak limit \(\omega\), necessarily invariant.
For a continuous positive two-symbol predictor \(Q(p,x)\)
depending on past and state, the loss of the equal-probability
word is at least \(\log\max_x N_n^V(x)\) **in expectation**:
prefix products of the assigned probabilities sum to at most
one, since all further state inputs are determined by the
initial state and the chosen digits. Divide by \(n\) and
pass to the limit. Taking the infimum of these expected losses
gives \(H_\omega(z_0\mid\mathcal P_0,V)\) by continuous
approximation of the conditional probabilities after a small
positive regularization. This gives the lower variational
bound. The ergodic component is measurable from the past by
backward word frequencies, so conditional entropy is the
mean of its component values.

Conversely for any ergodic \(\omega\), the conditional log
probability of the sampled length-\(n\) prefix given past
and state divided by \(-n\) converges almost surely to
\(b_V=H_\omega(z_0\mid\mathcal P_0,V)\), by the same
invertible-branch chain rule as before and ergodicity.
Disintegration and the mass distribution principle give
a fiber of dimension at least \(b_V\). Hence the ergodic
maximum is attained and (RS4) holds.

One strengthening of [the rank-three entropy proof](check-universal.md)
is important. Its alternatives were \(d=1\) or \(f=0\),
where \(d=(h-b)/\chi_1\), \(f=(b-b_V)/\chi_2\).
The opposite-strip argument there also rules out \(b_V>0\)
when \(d=1\): use the full state dimension \(d+f\) and the
same multiplicity \(e^{n(b_V-o(1))}\) on each side.
The incidence exponent is then
\[
                 2(h-b_V)-\chi_2(d+f)
                     \le2\log2-\chi_2<0 .
\]
Thus positive \(b_V\) always forces \(h=b=b_V\).
As in RL, the state is determined by the past.
This step uses the same moving-chart sumset input as the
rank-three chapter. The geometric, conditional and summation
arguments in its §3 require the strict transverse gaps and
near-half contraction, independently of the critical equality.

For (RS5), any finite collection of first-return words at \(x\)
is prefix-free. Arbitrary concatenations remain in \(V^{-1}(x)\)
by contraction. For at least two words give them independent
probabilities \(e^{-u|w|}\) with sum one. The mass of a length-\(n\)
prefix is at most \(e^{u L}e^{-un}\), where \(L\) is the largest
word length, by parsing all complete words. Increasing the finite
collections proves the lower bound in (RS5). For the upper bound
choose a maximizing ergodic law of positive entropy as above.
By RL its state law is countably supported. Fix a positive-mass
state \(x\). For any \(u\) with the return sum at most one,
the number of complete concatenations of total length \(n\)
is at most \(e^{un}\), by the same prefix parsing and the
subprobability product bound. Almost every input starting at
\(x\) has infinitely many such return depths. If \(h>u\),
take \(\eta\in(0,h-u)\). The total probability of all those
words of mass at most \(e^{-n(h-\eta)}\) is summable over
depths, contrary to the entropy theorem and recurrence.
Thus \(h\le u\), proving the upper bound.

### The corresponding scalar count

At criticality all chart supports are the unit interval by
(R1). For any prescribed initial chart \(p\), let
\(N_n^p(y)\) count the length-\(n\) addresses of a reading \(y\).
With \(P(\phi)\) the ordinary first-width pressure,
\[
     \lim_{n\to\infty}\frac1n\log\max_y N_n^p(y)
                           =\max\{P(\phi),h_V\}.               \tag{RS6}
\]
The convergence is uniform over \(p\). Indeed use the same
trial argument as (RS4), now predicting from the reversed
history and current scalar. Both evolve uniquely for a
specified prefix by affine restriction. A finite initial
history can be used literally by taking the compact history
space with termination included; every averaged shift limit
is supported on infinite histories. Thus the upper exponent
is bounded by \(\sup_\omega b_\omega\). For ergodic laws with
\(d=1\) this is bounded by \(P(\phi)\) by the variational
principle, and for \(d<1\) the rank-three dichotomy makes
\(b_\omega=0\) or \(b_\omega=b_V\).
The reverse bounds follow from
\(\int N_n^p(y)\,dy=\sum_{|w|=n}W_w(p)\asymp e^{nP(\phi)}\)
and from the inclusion of every state fiber in one scalar
fiber. In the latter comparison two fixed distinct charts
give exactly the state fiber by (R8).

## 3. The explicit resonances are single-point junctions

Return to the sequence in [R1–R2](check-universal.md). Set
\(w=+ -^n,\ l=n+1\) and take the critical strength
\[
       \epsilon_n\sim V_0^{-1/4}2^{-n/4},\qquad
       V(w^\infty)=x_*=(0,x_{*,2}).
\]
By the symmetry of state reflection \(L_w\) and \(L_{-w}\)
both fix \(x_*\). Write \(K_\pm=L_\pm(K)\). All assertions
in this section hold for every sufficiently large \(n\).
They require **no** arithmetic assumption.

**Theorem RJ.** At this strength,
\[
 \begin{split}
     K_+\cap K_-&=\{x_*\},\\
     V^{-1}(x_*)&=\{w,-w\}^{\mathbb N},\\
     \max_x N_m^V(x)&=2^{\lceil m/l\rceil}\quad (m\ge1),\\
     h_V&=\log2/l .
 \end{split}                                                    \tag{RS7}
\]
The nontrivial fibers are exactly those over the countable set
\(\{L_b(x_*): b\text{ finite}\}\), including the empty word.
Each has a shortest uniquely specified prefix to the junction,
followed by the displayed independent block choices. Thus the
state coding is almost surely one-to-one under every nonatomic
ergodic sign source except possibly those supported on the
shifted block system. In particular it is one-to-one under
the actual sign law. The count in (RS6) is now strictly dominated
in exponent by the junction term, since \(P(\phi)=O(2^{-n})\).

### A cone through the common fixed point

The empty chart \(T_\varnothing\) is the affine normalization
of the horizontal coordinate with chord comparable to
\(\epsilon_n\). Write
\[
         \Delta=\tfrac12-T_\varnothing(+-^\infty)
                 =2^{-n-2}(1+o(1)).
\]
This follows from (R1) or directly by comparing \(w^\infty\)
to the endpoint within \([w]\). Every width of a word of
length at most \(2l\) is \(2^{-|v|}(1+o(1))\), uniformly
in history and word \(v\), since the child errors are
\(O(\epsilon_n^2)\) and \(n\epsilon_n^2\to0\).

For any point of \(K_+\), its displacement from the inner
endpoint \(V(+-^\infty)\) has nonnegative horizontal component
and vertical component bounded by \(C\epsilon_n\) times that
horizontal component in magnitude. This is the outer-endpoint
cone proof in U §3: at departure from the constant tail the
horizontal component is at least \(c\epsilon_n\), the vertical
one \(O(\epsilon_n^2)\), and the cone is preserved through
the common letters by the derivative gap \(s/r<1\).
The same statement with signs reflected holds for \(K_-\).
In particular it applies to \(x_*\) relative to each inner
endpoint.

If an address starts in plus but does not begin with \(w\),
it returns to plus after \(j<n\) minuses. Its normalized
distance to the inner endpoint is at least
\(2^{-j-2}(1+o(1))\), since the endpoint is kept by the other
child at the departure. This exceeds \((2-o(1))\Delta\)
or equals this order at \(j=n-1\). Subtracting the chord
from that endpoint to \(x_*\) shows that the displacement
of such a point from \(x_*\) obeys
\[
                          |u_2-x_{*,2}|
                               \le C\epsilon_n |u_1|.           \tag{RS8}
\]
Use reflection for a departing minus address. The same cone,
with its constant enlarged once, is preserved under every
letter applied to a pair of points in the small invariant
ball: the derivative in the horizontal direction has leading
coefficient \(r+O(\epsilon_n^2)\), the vertical coefficient
\(s+O(\epsilon_n^2)\), and the off-diagonal derivatives are
\(O(\epsilon_n)\). Integrate along the segment. Since both
whole blocks fix \(x_*\), remove all initial complete \(w,-w\)
blocks of any address until the first departure and pull the
comparison back. Infinite concatenations give \(x_*\) directly.
Thus (RS8) holds for **every** point of \(K\).

### Intersection and the sharp count

Suppose \(y\in K_+\cap K_-\). Its normalized horizontal
distance from each inner endpoint is between \(0\) and
\(2\Delta\). The departure bound forces the plus address
to start with \(+ -^{n-1}\) and the minus address with its
reflection. For any nonzero displacement of such a point
from the inner endpoint of its own branch, the signed
vertical-to-horizontal slope is
\[
         \pm\epsilon_n a\sqrt{\sigma}\,
                \frac{1-2\sigma}{1-\sigma}+o(\epsilon_n),
                \qquad \sigma=s/r .                            \tag{RS9}
\]
To verify this for the plus sign, remove the common prefix
\(+ -^{n-1}\) from the two inputs. The residual secant
against the all-minus endpoint belongs to the horizontal
\(O(\epsilon_n)\) cone, even if its length is very small.
In (U14) the rank-one term on such secants has magnitude
comparable to \(A(+ -^{n-1})\) times their length, while
the transverse error divided by that magnitude is
\(O(D(+ -^{n-1}))=o(\epsilon_n)\). The error estimate on
secants follows as in (R5), with constants bounded through
zero strength on the unscaled state ball. The remaining
direction is the normalized plane coefficient of
\(+ -^{n-1}\), giving (RS9) by (U13). The same holds for
\(+ -^n\). Reflection gives the minus sign. The leading
coefficient in (RS9) is bounded away from zero in units
of \(\epsilon_n\) because \(s<1/4\) is fixed.

The two inner endpoints have the **same vertical coordinate**.
Their nonnegative horizontal distances to \(y\) sum to
\(2\Delta\) in normalized units. Formula (RS9) therefore forces
both distances to be \((1+o(1))\Delta\); the zero-distance
case is impossible using the nonzero other slope. By the
departure bound now the entire first \(w\) and \(-w\) are
forced on the respective sides. Thus a nonzero displacement
of \(y\) from \(x_*\) must have both slopes in (RS9), by
applying the rank-one comparison to \(L_w,L_{-w}\) on
displacements from \(x_*\) satisfying (RS8). This is impossible.
It proves the singleton intersection.

At \(x_*\) both whole blocks return to \(x_*\), and the
forced alternatives exhaust all choices since these projective
maps are injective. At any other state the first digit is
unique until the junction is reached. Thus any nontrivial
fiber has the stated shortest prefix and subsequent free
block structure. Two opposite blocks differ at the first
digit, so the exact prefix count and dimension follow at once.
The set of addresses reaching the junction is the countable
union over finite prefixes of the block system. A stationary
ergodic process charging it must be supported on the finite
union of phases of that closed block system: almost surely
after the first hit the shifted word belongs to that union,
so the frequency of its complement is zero. The actual law
is mixing with full support and cannot be such a process.
The two exponents in (RS6) have the claimed strict comparison
by (R1) and the pressure computation there. This proves RJ.

## 4. Connected state spaces with dense infinite branching

There is a topological change invisible in the full scalar
interval. At **every** weak critical rank-three strength the
state set \(K\) is connected. Indeed the empty chart covers
the midpoint by (R1). An address of it and its sign reflection
give exactly the same state and opposite first signs.
Thus \(K_+\cap K_-\ne\varnothing\). Start with a compact
connected invariant ball containing \(K\) and iterate the
union of its two images. At each step these images still
contain the intersecting first pieces of \(K\), hence their
union stays connected. Their nested intersection is \(K\)
by contraction. The same holds for every cylinder copy.

At the strengths in RJ the state space is a **dendrite**,
a compact connected locally connected metric space with no
simple closed curve. Moreover every point \(L_b(x_*)\)
has countably infinite order, meaning that removing it leaves
countably infinitely many connected components. Such points
are dense.

For local connectedness take all cylinder copies at one
large depth meeting a fixed point \(x\). Their union is
connected, has arbitrarily small diameter and contains a
relative neighborhood of \(x\): the finitely many other
compact copies have positive distance from \(x\). This is
the connected-neighborhood criterion for local connectedness.
A simple closed curve in \(K\) must lie in a single first
piece, since a circle with at most one point removed remains
connected while the first pieces minus their common junction
are separated. Repeating within that piece by injectivity
would put it in arbitrarily small cylinders, impossible.

For each \(j\), the \(2^j\) different concatenations of
\(j\) blocks give nondegenerate subcontinua meeting pairwise
only at \(x_*\). This follows at their first split by (RS7)
and every common block prefix fixes \(x_*\).
Any two points chosen off the junction in different such
copies cannot lie in a common component after deleting it.
Indeed a connected subset of a dendrite contains the unique
arc between any two of its points. The arcs from the two
points to the junction lie in the respective copies, and
together form their unique connecting arc. Equivalently
one may use local arcwise connectivity of an open component
and the absence of circles. The same argument inside the
copy \(L_b(K)\) proves the lower bound at every translated
junction. Components of the open complement of a point
are open by local connectedness, so separability makes their
number countable. Finally there is a translated junction
in every cylinder, proving density. By (R8) the observed
support of any pair of distinct charts is bi-Lipschitz to
this dendrite, hence records the same branching without
hidden-state labels.

### The geometric dimension of the dendrite

Write \(\phi,\xi\) for the Hölder potentials of the two
singular contractions, so the scales are comparable to
\(A(w)=e^{S_n\phi}\), \(C(w)=e^{S_n\xi}\).
Let \(D>0\) solve \(P(\phi+D\xi)=0\).
At these resonances
\[
                   \dim_H K=\dim_B K=1+D.                      \tag{RS10}
\]
Indeed a cylinder of transverse width comparable to \(r\)
is covered by \(O(A(w)/r)\) balls of radius \(r\), by
(U14). Stop at the first \(C(w)\le r\) and sum this bound
using the equilibrium cylinder weights comparable to
\(A(w)C(w)^D\). The resulting upper box bound is \(1+D\).
For the lower bound the equilibrium law has
\(h=\chi_1+D\chi_2>\chi_1\). This precludes the state-collapse
alternative since the entropy of any collapsed process is
at most \(\log2/l\) by (RS4) and (RS7), while
\(\chi_1\) is near \(\log2\). The entropy argument gives
\(d=1,\ b_V=0,\ f=D\) and state dimension \(1+D\) conditional
on almost every stationary past. One such measure is enough
for the lower bound. This proves (RS10). In particular the
positive-dimension excess over an arc is
\[
               D\sim\frac{2^{-n-1}}{-\log s}
                           \qquad(n\to\infty)
\]
by (R1), the resonance asymptotic and the uniform transverse
log costs. The branch multiplicity exponent \(\log2/(n+1)\)
is much larger.

## 5. Detecting the junction by a transition in high moments

Use the **actual sign probability** \(\nu\) on codes and push
it forward by the state, by any fixed finite tuple including
two distinct charts, or by just **one** normalized chart
\(T_p\). Write \(\mu\) for the resulting probability.
No hidden labels or knowledge of the orbit of the junction
will be needed for the detection test.

For \(q>1\) use mesh-\(r\) half-open cubes on the observation
space and take
\[
       \tau_\mu(q)=
          \lim_{r\downarrow0}
          \frac{\log\sum_I\mu(I)^q}{\log r}.
\]
Define the analytic pressure branch \(\tau_0(q)\) by
\[
                  P(q\psi-\tau_0(q)\phi)=0 ,
\]
where \(\psi\) is the actual normalized sign-mass potential.
For the block subsystem \(\mathcal B=\{w,-w\}\) of (RS7)
define \(d_R\) by
\[
   \lim_{j\to\infty}j^{-1}
    \log\sum_{U\in\mathcal B^j}\nu[U]\,A(U)^{-d_R}=0 .          \tag{RS11}
\]
This is the pressure on the two-symbol block shift; bounded
distortion gives the same equation with \(W_U(p)\) in place
of \(A(U)\). It has a unique root, and
\[
                         d_R=1-1/l+O(\epsilon_n^2).             \tag{RS12}
\]
In fact the log word masses and log widths are
\(-jl\log2+O(jl\epsilon_n^2)\) uniformly and there are \(2^j\)
words. The error constant in (RS12) is independent of \(n\).

**Theorem RH.** For every sufficiently late resonance (RS7)
one has, simultaneously at every \(q>1\),
\[
                \tau_\mu(q)=\min\{\tau_0(q),q d_R\}.           \tag{RS13}
\]
The same equality holds on restricting the measure to **any**
open set of positive mass and normalizing, after a bounded
positive density change, or after any bi-Lipschitz change of
coordinates. Here a bounded positive change has density
bounded above and away from zero on the retained set.

There is precisely one positive-order transition \(q_*>1\),
characterized by \(\tau_0(q_*)/q_*=d_R\), and
\[
                      q_*=l+O(l^2\epsilon_n^2).
                                                                  \tag{RS14}
\]
Thus **rounding the observed order of transition gives the
integer return length**, and \(2^{1/l}\) is the exact
per-symbol growth factor of hidden state multiplicity.
Only the scalar measure germ in a neighborhood is needed.
No assertion is made for a single sequence of centered ball
masses without the neighboring measure.

### Local mass at the junction

In the state metric the probability of a radius-\(r\) ball
about \(x_*\) is comparable to \(r^{d_R}\). This also holds
in a single chart at its junction value, since (RS8) and
the chart gradient estimates make the scalar distance from
that value comparable to the state distance on all of \(K\).
Here constants may depend on the fixed resonance.

Indeed, for a complete block word \(U\) and any state \(z\in K\),
\[
                \|L_U(z)-x_*\|\asymp A(U)\|z-x_*\|.
\]
Use the cone (RS8), preservation of that cone, and the
horizontal derivative or the secant formula (U14). For
clarity the leading term of the secant is \(A(U)\) times
a vector of norm comparable to \(\|z-x_*\|\), because
\(Q_{\bar U}\) has a horizontal derivative bounded away
from zero on this cone. The remainder divided by \(A(U)\)
decays like \(D(U)\) times the secant length, so is negligible
for long \(U\). Finitely many short words are handled by
invertibility, and \(L_U(x_*)=x_*\).
States coded by an initial length-\(l\) word other than the
two blocks stay a fixed positive distance from the junction,
by compactness and (RS7). Thus closeness at radius \(r\)
requires an initial concatenation through the first block
scale \(A(U)\le C r\). Conversely all addresses continuing
concatenations through \(A(U)\le c r\) are close.
At either cut the scales are comparable to \(r\), and
\[
       \sum_{\text{cut }U}\nu[U] A(U)^{-d_R}\asymp1
\]
by the Gibbs bounds of the pressure-zero block law in
(RS11). This proves the mass comparison. After any fixed
prefix \(b\), the corresponding lower bound survives with
another constant by Lipschitz continuity and the Gibbs lower
comparison. The junction contribution to the moment sum
is therefore at least \(c r^{q d_R}\) even within any open
set containing one of the translated junctions with its
small neighborhood. Indeed a ball of radius \(r\) meets
at most a fixed number of mesh cubes.

### The analytic part of the lower bound

Stop the unrestricted symbolic cylinders at \(A(w)\le r\).
Their image diameters in any of the indicated observations
are \(O(r)\) by (U14). They give a lower bound on the moment
sum by \(c\sum_w \nu[w]^q\): the mass of each word is
split over a bounded number of cells, and summing positive
masses before raising to \(q>1\) only increases the result.
The sum is comparable to \(r^{\tau_0(q)}\) by the Gibbs
comparison for the pressure-zero potential in its definition.
Restart after any fixed prefix by bounded distortion.
Every positive-mass open set contains an entire image
cylinder, and hence admits both this lower bound and the
junction contribution. This proves the upper bounds on
\(\tau_\mu\) in (RS13), including the direction of the
inequality upon division by \(\log r<0\).

### An upper bound on the moments

It suffices to bound the sum in one scalar projection since
passing to the state or a tuple refines the observation up to
a bounded number of grid cells per image of a small cube.
Equivalently group the portions of the mass of each state
cube by the scalar cells they meet, costing a bounded factor
by convexity. Use the empirical word argument of
[the uniform word-count chapter](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/intervals.md)
with the corrected entropy alternative of (RS4).
For any invariant test input \(\omega\), let
\[
  h=h_\omega,\quad b=H_\omega(z_0\mid\mathcal P_0,T_p(z)),\quad
    m=\int\psi\,d\omega,\qquad X=-\int\phi\,d\omega .
\]
In this conditional entropy the reversed past \(p\) is the
random adjacent history under the test law. Write
\(\tau=\min(\tau_0(q),q d_R)\). We claim
\[
                    h+qm+(q-1)b\le-\tau X.                     \tag{RS15}
\]
All the quantities on the left are affine under ergodic
decomposition, since the component is measured by the
past. Check the ergodic cases separately.

* For \(b=0\) use the pressure inequality for \(q\psi-\tau_0(q)\phi\).
* For \(b=h-X\) use \(h+m\le0\) and \(\tau_0(q)\le q-1\).
  The latter follows by testing its pressure equation with
  the actual input, which is critical.
* In the remaining case \(h=b=b_V>0\). The state has
  more than one possible address with positive probability
  by the conditional entropy. By (RS7) the process is
  supported on the shifted block system. On this subsystem
  \(h+m+d_R X\le0\). In detail, words extending over whole
  blocks have bounded partition sums for \(\psi-d_R\phi\)
  by (RS11) and the Gibbs bounds. At most two partial end
  blocks and the finitely many choices of phase cost a
  constant at fixed \(l\). Applying the entropy inequality
  to the length-\(k\) distribution and dividing by \(k\)
  proves the claim. Therefore \(q(h+m)\le-q d_R X\).

For completeness fix any small \(\eta>0\). Around each
invariant law take a weak neighborhood so that, for long
words whose periodic empirical laws lie in it, the following
bounds hold simultaneously:
\[
 \begin{gathered}
   \#\{\text{words of length }k\}\le e^{k(h+\eta)},\qquad
   \nu[w]\le C e^{k(m+\eta)},\\
   |-\log A(w)-kX|\le k\eta+C,\qquad
   \#\{\text{stopped hulls of length }k\text{ meeting one cell}\}
                                              \le e^{k(b+\eta)} .
 \end{gathered}
\]
The first follows by the finite-memory prediction argument of
§1, and the next two by bounded distortion. For the last
one choose a positive continuous predictor on the past and
normalized scalar with mean log loss below \(b+\eta/3\).
This is possible by relative entropy and continuous approximation,
as in (RS4). At the center of the tested cell invert the
known prefix restriction and clip to the unit interval.
For a counted word the normalized errors at positions \(j<k\)
are \(O(0.51^{k-j})\), since its width is comparable to the
cell. The history padding errors are exponentially small
from the initial end. Thus uniform continuity changes the
cumulative log loss by \(o(k)\) and the empirical-neighborhood
bound applies. The trial probabilities sum to at most one.
This is the same prediction proof even when different codes
can have identical full states.

Take a finite cover of the invariant measures by these
neighborhoods, assigning each stopped word to one class.
A class at length \(k\) has total contribution to the
moment sum bounded by
\[
                C_q\exp k\big[h+qm+(q-1)b+O_q(\eta)\big]
\]
using the cell multiplicity bound and convexity. There are
\(O(1+|\log r|)\) possible lengths; combining their classes
costs at most a fixed power of this number. Use (RS15),
the width test, \(k\asymp|\log r|\), and send \(\eta\)
to zero to obtain the other direction in (RS13).

Bounded two-sided changes of density cost constant factors;
bi-Lipschitz changes of coordinates cost bounded multiplicity
of the two grids in both directions by packing. Restriction
only decreases the unnormalized upper bound. These arguments
justify the full invariance assertion.

### Reading the block length

For finite \(q>1\) the Gibbs equilibrium \(\lambda_q\)
of \(q\psi-\tau_0(q)\phi\) has strictly positive entropy.
Implicit differentiation of pressure gives
\[
       \frac{d}{dq}\frac{\tau_0(q)}q
          =\frac{h(\lambda_q)}{q^2(-\int\phi\,d\lambda_q)}>0 .
\]
The near-half one-letter estimates give uniformly for all
\(q>1\)
\[
                 \frac{\tau_0(q)}q=1-\frac1q+O(\epsilon_n^2).
\]
For example compare each of the two potentials per unit
with \(-\log2\) using their uniform ratio expansions and
\(0\le\tau_0(q)\le q-1\). At \(q=1\) the ratio is zero.
By (RS12), \(1/l\) dominates \(\epsilon_n^2=O(2^{-n/2})\).
Consequently the ratio crosses \(d_R\) exactly once, at an
order satisfying \(1/q_*=1/l+O(\epsilon_n^2)\), which proves
(RS14). The crossing is strict in derivative by the displayed
positive entropy. It is therefore a genuine nondifferentiable
point, visible without knowing the two separate analytic
expressions. This completes RH.

For comparison, if \(h_V=0\) the same upper argument omits
the last case of (RS15), so \(\tau_\mu(q)=\tau_0(q)\) for
every \(q>1\), with no transition. This applies for instance
at the generic critical strengths in
[the rank-three theorem](check-universal.md). A minimal
common-state ambiguity, undetectable as an atom of the actual
forecast, can therefore be detected by the high-order moment
curve of that very law.

## 6. A scalar pressure test for the infinite-band perturbation

[The higher-dimensional construction](check-universal.md)
gave pairs on each fixed round sphere with identical leading
one- and two-chart invariants \(c,\theta\), but respectively
finite and infinite minimum directed dimension for mixed heat
gaps with stationary concentration. Can the hidden distinction
be detected from the measure of just one scalar? The answer
is yes in the following explicit infinite-dimensional cone.

In dimension \(d\) take the normalized zonal basis \(e_j\)
and recurrence coefficients \(a_j\) from U §7, and use
\[
       f=e_1+\gamma e_3+\eta g,\qquad e=\epsilon^2 .
\]
Here \(g\) is any odd bounded height function orthogonal
to \(e_1,e_3\), of supremum norm at most one, and
\(g_5=\langle g,e_5\rangle\) has magnitude bounded below by
a fixed positive constant. Choose
\(0<|\gamma|\le\gamma_0(d)\) and
\(e+|\eta|\le c_0(d)|\gamma|\), with \(e>0\).
Smallness constants may also depend on that lower bound.
Use the actual critical heat step. For the placement
interpretation take analytic \(g\) with infinitely many
nonzero coefficients and choose the perturbation small
also in \(C^1\), as in that construction.

**Theorem HT.** From the high-order moment exponents of one
scalar in this family, one can recover the sphere dimension
and distinguish \(\eta=0\) from \(\eta\ne0\), even when \(g\)
itself is unknown. For a **fixed known** such \(g\) the
exponents recover all three parameters \(e,\gamma,\eta\).
The only data needed are the limiting slope at infinity
and the second and third derivatives at one from the right.
The measure may be restricted to any positive-mass open
region, multiplied by unknown weights bounded above and away
from zero and normalized, and observed after a bi-Lipschitz
embedding.

In particular, in the alternative of a cubic sensor versus a
genuine infinite analytic tail of the stated kind, these data
detect whether finite mixed-gap placement under concentration
is possible. The infinite-tail assumption on the nonzero
alternative matters. The same detector would also respond
to an added pure fifth harmonic, which has finite bandwidth.
No unrestricted recognition of spectral support from three
numbers is claimed.

### The moment coordinates and their expansion

Use \(B(q)=-\tau_\mu(q)\) and the three quantities
of [IR, (I22)–(I27)](universality-inverse.md),
\[
 L=\log2,\qquad S_*=L\left(1+\lim_{q\to\infty}B(q)/q\right),
 \quad V_*=L B''(1+),\qquad C_*=(L/6)B'''(1+).
\]
The pressure and endpoint formulas there apply to this
cone: [the odd-tail extension (R10)](check-universal.md)
gives the angular separation, the all-input entropy identity,
and the sign-change penalty as in U §§4–6, precisely the
ingredients in (I22)–(I24). In particular there is no
junction correction from (RS13) for this different family.
The same proof by cell counts and a whole cylinder inside
the restriction gives the changes of measure asserted above.

Let \(\lambda_j=2^{-j(j+d-1)/d}\) in the following leading
coefficient calculation, \(r=1/2\), and write
\(f_j=\langle f,e_j\rangle\). Define the sequence
\[
 p_j=3r^j+2\!\sum_{\substack{k\ge3\\ k\ {\rm odd}}}
              f_k^2\lambda_k^j
     -\!\sum_{\substack{k\ge2\\ k\ {\rm even}}}
         (a_k f_{k-1}+a_{k+1}f_{k+1})^2(\lambda_k/r)^j,
                       \qquad j\ge1 .                           \tag{RS16}
\]
The expansions of the three quantities are
\[
 S_*=e S(p)+O(e^2),\quad V_*=e^2 V(p)+O(e^3),\quad
 C_*=e^3 C(p)+O(e^4),
\]
\[
 S(p)=\sum_j p_j,\qquad V(p)=\sum_jp_j^2,\qquad
 C(p)=\sum_{i,j\ge1}p_i p_j p_{i+j}.
\]
Indeed the fluctuation potential is three times the first
log normalizer minus the second one, up to a constant.
In the first column the lag-\(j\) term for each odd mode
is \(f_k^2\lambda_k^j\). In the two-minor column replacing
the constant by an odd mode \(k\ge3\) while keeping degree
one subtracts one such copy. Replacing degree one by even
degree \(k\ge2\) instead uses the coupling of \(f e_1\)
and the ratio \(\lambda_k/r\). Each coupling is paired with
its transpose, giving (RS16). The fair second and third
cumulants use respectively equal edges and the six orders
of each triangle, as in (I26). All remainders divided by
their indicated powers are analytic and uniformly bounded
with fixed derivatives near the origin. Indeed the mark
perturbations have bounded operator norm, the normalized
eigenvector recursions contract on a common neighborhood,
and the pressure derivatives use a common Hölder ball.
The positive square root admits the analytic extension
\(\sqrt{V_*}=e(\sqrt{V(p)}+O(e))\).

### Three independent directions in the pressure derivatives

Put \(A=a_2^2=2d/(d+3)\), \(s=\lambda_2/r=2^{-1-2/d}\)
and \(b=\lambda_4/r=8s^6\), so \(0<A<2\) and \(0<s<1/2\).
At \(\gamma=\eta=0\) the leading sequence is
\(p^0_j=3r^j-As^j\).
At \(\eta=0\), (RS16) gives
\[
       \partial_\gamma p_j=-2a_2a_3s^j+O_d(|\gamma|2^{-j}),
       \qquad
       \partial_\eta p_j=-2a_4a_5\gamma g_5\, b^j .             \tag{RS17}
\]
The latter identity is exact in this leading coefficient: the
only existing coupling that can pair with a new tail coefficient
is the even degree-four one. In particular the sign of a weak
fifth contribution would be invisible at this order without
the degree-three background.

For a positive parameter \(x<1\) let
\[
 W(x)=\frac{x}{1-x},\quad
 P(x)=3W(rx)-A W(sx),\quad
 T(x)=P(x)^2+2[3P(r)W(rx)-A P(s)W(sx)] .
\]
The first variations of \(S,V,C\) at \(p^0\) in the direction
\((x^j)_{j\ge1}\) are respectively \(W(x),2P(x),T(x)\).
For the third, differentiation at the summed lag contributes
\(P(x)^2\); the two other slots use
\(p^0_{i+j}=3r^{i+j}-As^{i+j}\). We need
\[
       \det\big[\,W(x),P(x),T(x)\,\big]_{x=r,s,8s^6}<0
                       \quad(0<A<2,\ 0<s<1/2).                 \tag{RS18}
\]
Here is a small rational polynomial certificate, given explicitly
to make the sign check reproducible. Set
\[
 \begin{split}
   H&=(2-s)(1-s^2),\quad
   P_r=(2-s-As)(1-s^2),\quad
   P_s=3s(1-s^2)-As^2(2-s),\\
   D(x)&=(2-x)(1-sx),\qquad
   U(x)=3-2As+s(A-3)x,\\
   E(x)&=3P_r(1-sx)-AP_s s(2-x).
 \end{split}
\]
Form the polynomial \(F(A,s)\) as **minus** the determinant
of the rows at \(x=1/2,s,8s^6\),
\[
 \left[D(x)^2,\ (1-x)U(x)D(x),\
        (1-x)\big(x U(x)^2 H+2 E(x)D(x)\big)\right].
\]
This clears (RS18) by positive row factors \((1-x)D(x)^2/x\)
and the positive column factor \(H\). The degrees are at most
3 in \(A\) and 36 in \(s\). Write \(f_{ij}=[A^i s^j]F\).
In
\[
    (1+y)^3\,2^{36}(1+z)^{36}
                F\!\left(\frac{2y}{1+y},\frac{z}{2(1+z)}\right)
\]
the coefficients at \(z^0,z^{36}\) vanish, and the minima over
powers \(z^1,\ldots,z^{35}\) in rows \(y^0,\ldots,y^3\) are
respectively
\[
   81629337600,\quad 81629337600,\quad
   27209779200,\quad 3023308800 .
\]
These are finite rational checks; the complete expansion rule
for row \(a\) and column \(k\) is
\[
     \sum_{i\le a,\ j\le k} f_{ij}\,2^{36+i-j}
                  {3-i\choose a-i}{36-j\choose k-j}.
\]
Thus the transformed polynomial is strictly positive for
\(y,z>0\), proving (RS18).

Since \(p^0\) is three times the \(r\) direction minus \(A\)
times the \(s\) direction, (RS18) proves independence of
the variations along \(p^0,(s^j),(b^j)\).
The first direction scales \(S,V,C\) with degrees \(1,2,3\).
Consequently the two scale-free functions
\(S/\sqrt V,\ C/V^{3/2}\) have independent derivatives
on the other two directions.

### The detector and inversion

Use the two original coordinates
\[
   J_1=\sqrt{V_*},\quad
   J_2=\frac{3C_*-S_*V_*}{S_*(S_*^2-3V_*)},
                  \qquad J_3=S_*/\sqrt{V_*}.
\]
The strict dimension ordering and nonzero cubic
\(\partial_\gamma J_2\) at zero in (I27) apply by continuity.
Here the limiting value at \((e,\gamma,\eta)=(0,0,0)\)
does not depend on \(g\). Shrink the window at each dimension
so that the difference from that limiting value is less than
one third of its distance to the nearest neighboring dimension.
This identifies \(d\). The ratios extend analytically since
\(S(p^0)^2-3V(p^0)>0\) by (I27).

At fixed \(d\) let \(F_d(J_1,J_2)\) be the value of \(J_3\)
predicted by the **cubic** family \(\eta=0\), using its
local inverse on a full neighborhood of the origin in the
analytic coordinates (centered at their limiting values).
Define the observable discrepancy
\[
                        D=J_3-F_d(J_1,J_2).
\]
The joint map can be treated on the entire parameter
neighborhood for the analytic calculations, even where
we have not proved the sensor theorem. Along \(\eta=0\)
the discrepancy vanishes identically. At \(e=\eta=0\),
the derivative in \(\eta\) equals
\[
             \partial_\eta D=K_d\,\gamma g_5+O_d(\gamma^2),
                                  \qquad K_d\ne0.              \tag{RS19}
\]
Indeed the first row of the full Jacobian there is
\((\sqrt{V(p)},0,0)\); the determinant divided by the
invertible two-coordinate Jacobian is the derivative of
the discrepancy. Formula (RS17), (RS18) and the nonzero
change of scale-free coordinates from
\((S/\sqrt V,C/V^{3/2})\) to \((J_2,J_3)\)
give the nonzero first-order term. Bounded derivatives
now yield
\[
       D=\eta\big(K_d\gamma g_5+
                      O_d(\gamma^2+e+|\eta|)\big).             \tag{RS20}
\]
This proves detection with a quantitative lower bound
\(c_d|\eta\gamma|\) in the stated cone, by decreasing its
constants. It makes no assumption about the sign of the
unknown fifth coefficient.

For fixed \(g\), solve for \(e,\gamma\) analytically from
\((J_1,J_2)\) and the additional coordinate \(\eta\).
The derivative of the remaining \(J_3\) **at fixed**
\((J_1,J_2)\) is again
\(K_d\gamma g_5+O_d(\gamma^2+e+|\eta|)\):
at \(\eta=0\) it is exactly the discrepancy derivative,
and the extension follows by bounded derivatives.
Along a segment between two candidate \(\eta\)'s with
the same measured first coordinates, \(\gamma\) changes
by at most a constant times the segment length, by the
implicit map. The two endpoint bounds
\(|\eta_i|+e_i\le c_0|\gamma_i|\) imply the segment length
is at most \(2c_0\max_i|\gamma_i|\). Thus throughout
that segment \(\gamma\) has one sign and magnitude at least
half the endpoint maximum, and \(e+|\eta|\) is at most
a fixed multiple of \(c_0\max_i|\gamma_i|\) in absolute
size. The derivative therefore keeps a strict sign.
Equal \(J_3\) forces equal \(\eta\), then both remaining
parameters coincide. Together with the alternatives for
mixed placement in [the construction §8](check-universal.md)
this proves HT.

### Sharp limitation of the low-order data

For the two sensors in that construction choose the infinite
analytic tail with nonzero fifth coefficient and the above
smallness margins. Exact matching of \(c,\theta\) still
allows \(\eta\ne0\) by the original implicit function argument.
Nevertheless (RS20) gives different scalar pressure data,
so the matching cannot preserve all the local scalar moment
exponents under any of the stated changes of observation.
In particular adding the higher-order test resolves the
finite-versus-infinite mixed placement ambiguity within this
cone. A general replacement for the tail hypothesis is a
separate question.

## 7. No finite regular list certifies non-placement in the unrestricted cone

The response to a genuinely unknown tail is different.
Let \(d\) be any fixed positive integer, and consider a small
open neighborhood of a strictly increasing cubic sensor
\(e_1+\gamma e_3\) with nonzero \(\gamma\), at a fixed
sufficiently small positive strength with **strict** margin
in (R10)(i). Add arbitrary small odd analytic tails of degrees
\(j\ge5\), keeping the first and third coefficients fixed.
A convenient real Banach space for the tails is
\[
  \mathcal H=\left\{z:\sum_{\substack{j\ge5\\ j\ {\rm odd}}}
                   e^{j^2}|z_j|<\infty\right\},\qquad
                  f_z=e_1+\gamma e_3+\sum z_j e_j .
\]
Take a small open ball \(\mathcal U\) about zero.
The series is uniformly analytic on compact complex disks
and depends continuously on \(z\) there, by the at-most-
exponential growth of the polynomial recurrence. Thus the
ball can enforce strict monotonicity with derivative bounded
below, positive likelihoods and the full perturbation
estimate in [R10](check-universal.md). Use the unique local
critical heat step \(r=r(z)\). Every experiment in this
ball has least smooth dimension \(d\), by the height inverse
of [the earlier construction](check-universal.md).
The strength and the elementary spacing are never sent to zero.

**Theorem NF.** Given *any countable collection* of real
analytic numerical tests on \(\mathcal U\), there is a residual
set of infinite-tail sensors such that each one enjoys the
following exact approximation property. Every finite selection
of tests at that sensor, with their actual real values, can
be matched **exactly** by a finite polynomial sensor in
\(\mathcal U\), arbitrarily close to it in \(\mathcal H\).
In particular a sequence of polynomial sensors tending to that
one infinite-tail sensor may preserve successively the first
\(1,2,3,\ldots\) prescribed lists in full.

Every such polynomial sensor has a finite mixed-gap directed
placement dimension. The residual infinite-tail ones admit
no finite mixed-gap directed placement under stationary
concentration. One may include, in the countable collection,

* the critical step, the mean costs, \(c,\theta\), the
  extremal mass exponent \(d_*\), and therefore all the
  leading radial and shifted decoding limits they determine;
* the scalar moment exponent \(B(q)\) and arbitrarily many
  of its order derivatives at any prescribed countable set
  of real orders \(q>1\), including the right derivatives
  at one;
* all finite stationary word probabilities at any prescribed
  countable collection of fixed time schedules, including
  the table at the experiment's own critical tick.

As a consequence **no finite terminating adaptive protocol**
using a prescribed countable library of these exact tests
can decide finite versus infinite mixed placement on the
whole class. This also rules out finite certificates of
non-placement for each of the residual infinite-tail sensors
with respect to that library. This claim allows the choice of
the next test and the stopping rule to depend arbitrarily
on earlier real answers. A continuum of adaptively chosen
real orders, or an infinite sequence of measured answers,
is a different protocol.

### Proof of the approximation property

For a finite sublist let \(F:\mathcal U\to\mathbb R^m\) be
its analytic map, and \(r_0\) the largest rank of its
Fréchet derivative anywhere on the ball. The locus of this
rank is open and dense. Indeed at a witness choose \(r_0\)
outputs and \(r_0\) finite-support directions with nonzero
differential minor, by density of the finite-support vectors.
The determinant of that minor in the same directions is
analytic throughout the ball and cannot vanish on an open
subset: restrict to a line segment toward the witness and
use the one-variable identity theorem. The rank-zero case is
immediate.

At a point \(z\) of maximal rank choose such directions
\(u_1,\ldots,u_{r_0}\) and outputs \(F_0\) there. Near \(z\)
the other outputs are functions of \(F_0\) alone.
To check this without a general infinite-dimensional rank
theorem, split the domain as the span of these directions
plus \(\ker DF_0(z)\), and use \(F_0\) and the kernel
coordinate as local coordinates by the inverse function
theorem. In the new coordinates the derivative of any other
output along the kernel coordinates vanishes everywhere
nearby by maximality of the rank. On a product neighborhood
integrate along line segments in those coordinates. This
proves the assertion, including local constancy at rank zero.

Now truncate \(z\) to a polynomial \(z^{(n)}\). For large
\(n\) solve
\[
 F_0\!\left(z^{(n)}+\sum_{j=1}^{r_0}t_j u_j\right)=F_0(z)
\]
with \(t_j\to0\) by the same local coordinates. The corrected
sequence still consists of finite-support vectors and now
matches **all** the specified components of \(F\). Intersect
the maximal-rank sets over the countably many finite lists.
Also exclude the meager union of the finite-dimensional
coordinate subspaces. This proves NF by Baire's theorem.
For the protocol consequence run the decision rule at any
one of these residual inputs. Its finite transcript is
matched by a polynomial with the same answers at every
queried position. Induction on the transcript gives the
same next queries and the same decision, contradicting
correctness on both sensors.

### Verification for the stated data

Choose the ball so that the joint operator perturbation in
mark and heat step lies in the common complex contraction
neighborhood of [the odd likelihood proof](check-universal.md).
The scalar observables in the statement are indeed analytic
functionals on this ball. For clarity, one can approximate
the input column recursions by finite signed products.
The geometric remainder holds in a common Hölder norm after
slightly weakening its exponent, so their uniform analytic
limits and the associated log potentials depend analytically
on \(z\). Pressure near any fixed real potential and its
finite derivatives are analytic by the isolated transfer
eigenvalue. The critical solution is analytic by the ordinary
implicit equation with nonzero heat derivative. Positivity of
the variance and the sign-change penalty hold on the whole
small ball. Thus \(d_*\) is evaluated on the fixed sign, and
\(B(q)\) is the analytic pressure root with nonzero denominator
\(\int\phi\,d\lambda_q<0\). This applies also to arbitrary
finite order derivatives at each prescribed \(q\).
The binary stationary word probabilities are finite products
of the heat and multiplication operators paired with the unit,
hence analytic as well. If desired, one can keep heat time
itself unchanged in every matched list by including its
analytic value.

For finite polynomials the orthogonal-polynomial recurrence
gives a uniformly bounded shift range for that individual mark.
The spectral chain in the reached height sector has one index
per degree, polynomial eigenfunction bounds, a strictly
positive continuous kernel, and Gaussian heat decay. Thus
[the mixed-gap construction §§8–9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md)
with the marks through its finite degree applies in one coordinate.
The actual likelihood is the corresponding linear combination
of the observed basis marks. The positive site likelihoods here
also follow directly from evaluation of the bounded polynomial
on the positive quadrature nodes in that construction.
The bound on jumps may depend on the polynomial and need
not remain bounded along the approximations. For infinitely
many nonzero coefficients the one-step terminal-energy
count (RZ3), as in §6, excludes all finite placement dimensions.
This comparison uses a mixed family of positive heat gaps
and \(\log N_\pi(e^{-u})=o(u)\), not a necessity claim
for one isolated clock.

The full spectral information can still distinguish the
alternatives. For instance at the fixed unit tick the complete
sequence of pair correlations of the signs is
\[
     \mathbb E[\xi_0\xi_k]
        =\epsilon^2\sum_{j\ge1}
                |\langle f_z,e_j\rangle|^2\lambda_j^k ,
                           \qquad k=1,2,\ldots .
\]
It determines the measure with atom masses
\(\epsilon^2\lambda_j|\langle f_z,e_j\rangle|^2\)
at the distinct positive multipliers by compact moment
uniqueness. Finiteness of its support is exactly the
finite-polynomial condition here. In fact each given finite
sensor has a finite certificate of this property within the
family: the first singular Hankel moment matrix yields a
nonzero polynomial of zero squared integral, so the measure
is supported on its finite root set. The asymmetry with NF
is essential. There is no bound on that finite rank as the
sensor varies, and the residual infinite sensors can match
each finite list with a different polynomial.

## 8. A one-sided criterion that survives the resonances

We now settle the **actual** posterior question at the late
resonances of RJ. The all-input formula (U23) is false there
and the worst-case exponent is the junction exponent (RS13).
Neither obstruction prevents the absolute arcsine law (U9).
We give details of the replacement for the exceptional-point
argument. In particular no decay exponent for high-switch
words at *all* scalar locations is asserted.

### A deterministic last-departure lemma

Let \(d_*\) be the constant-sign endpoint exponent of U §5.
In any normalized chart with the usual conditional or
unconditional sign law, the mass of a repeated plus word is
comparable to its width to the power \(d_*\), uniformly over
the preceding history, by exponential forgetting. Use the
scenery notation of [the critical endpoint theorem E′, §§7, 9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md).
It is an increasing union of ancestor measures, each an
affine image of a chart multiplied by its ancestral mass.
Assume local finiteness and the decaying sibling mass in
(Q29). Only local finiteness is needed in the following
implication.

If a point \(y\) has
\[
 \tau([y-r,y])\ge c r^{d_*},\qquad
 \tau([y,y+r])\le C r^{d_*+\eta}
                 \quad\text{for every sufficiently small } r, \tag{RS21}
\]
with \(\eta>0\), then it is an eventual plus endpoint in some
finite ancestor. The reflected version applies to minus endpoints.

Here is the proof directly in scenery units. For a small
\(r\) partition each ancestor into words at first cylinder
width below \(10r\). Their widths are at least \(4r\).
Take those meeting \([y-r,y]\). If such a word has a minus,
mark the parent of its **last minus**; let \(W\) be the
width of that parent. The right endpoint of the marked
parent lies at distance at least \(0.49W-r\) to the right
of \(y\), because the minus child contains a point of the
test interval and \(W\ge10r\). Consequently a fixed number
of pluses from this parent places a fixed positive fraction
of its mass inside \([y,y+2W]\). On a dyadic band
\(R\le W<2R\), marked parents have bounded multiplicity as
symbolic cylinders by contraction. Their combined mass is
at most \(C'R^{d_*+\eta}\) for small \(R\), by (RS21).
Each contributes only one possible final minus followed
by pluses to the stopping cut, of relative mass at most
\(C'(r/R)^{d_*}\). Therefore all last departures with
\(W\le r_0\) cost at most
\[
                           C'' r^{d_*} r_0^\eta .              \tag{RS22}
\]
This estimate is uniform in the ancestor because the
right-hand mass bound is on the full scenery.

Choose \(r_0\) small so (RS22) is less than half the lower
bound. For arbitrarily deep ancestors the remaining mass
reaches the \(r\)-test through a prefix followed entirely by
pluses from the first cut below \(r_0/4\). Its hull at the
latter cut has right endpoint within \(11r\) of \(y\), and
these candidate hulls have combined mass bounded below by a
positive constant depending on \(r_0\), since the relative
cost to the \(r\)-cut is \(O((r/r_0)^{d_*})\).
This includes the all-plus word of the ancestor.
The cuts below \(r_0/4\) persist in every larger ancestor
by exact affine restriction. On a compact neighborhood of
\(y\) their mass sum is finite, by local finiteness and
disjointness of the symbolic partition at the cut. Thus
their atomic right-endpoint measure has an atom at \(y\),
as follows by decreasing the \(11r\) neighborhoods to the
point. This proves the assertion. For a single starting
chart the same argument uses its finite cut. The lemma
avoids any coding separation test for necessity of the mark.

### A localized angular estimate

The converse to the lemma needs upper bounds only at
prescribed eventual addresses and their translates. The
following estimate accounts for the extra entropy at
\(x_*\) when the test chart is random.

Use \(A(v),D(v)\) for the first scalar and angle minor
scales in the rank-three chapter. Let \(N\to\infty\),
\(t=e^{-N}\), \(z\) a fixed target code and \(v\) any
fixed initial candidate word, possibly empty. The history
\(p\) has the stationary sign law conditioned on a specified
prefix \(b\) with \(D(b)\asymp A(v)\); comparability
constants are fixed. For all sufficiently late resonances
there exist \(\alpha,\beta>0\) such that, uniformly in
these data, for every fixed \(C\),
\[
 \mathbb E_{p\mid b}
 \nu\{x: |T_p(vx)-T_p(z)|\le C A(v)t,\
             \|V(vx)-V(z)\|\ge e^{-\alpha N}\}
                      \le C' e^{-(d_*+\beta)N}.                \tag{RS23}
\]
The constants may depend on the fixed resonance. The
upper bound applies also if the future input after \(v\)
has its conditional law, by bounded likelihoods.

We give details. For states \(X,Y\in K\) write
\(\Phi_p=G_p(X)-G_p(Y)\) in the corrected coordinate of U.
If \(p,p'\) share a word \(b'\), then
\[
 |\Phi_p-\Phi_{p'}|\le C_\epsilon D(b')\|X-Y\|.
\]
Moreover on a small test \(|\Phi_p|\le c_\epsilon\|X-Y\|\),
the vertical component of \(X-Y\) has magnitude at least
half the state distance. In that case
\[
 |\Phi_p-\Phi_{p'}|\ge c_\epsilon
               |(b_p-b_{p'})_2|\ \|X-Y\|
\]
by the direct two-coordinate calculation preceding (R8).
Since the angular coordinate separates the two next letters
at distance comparable to \(D(b')\), and its lower scale
ratio is bounded below by \(\sigma/2\), for some fixed
\(\kappa_0>0\)
\[
   \Pr_{p\mid b'}\{|T_p(X)-T_p(Y)|\le r\}
       \le C_\epsilon
            \left(\frac{r}{D(b')\|X-Y\|}\right)^{\kappa_0}.     \tag{RS24}
\]
Indeed two histories in the small event must share the
necessary further signs by (U13)–(U15). The conditional
probability per sign is at most \(0.51\). Large ratios are
trivial. We use \(T_p\) also for the scalar function of
a state here. The exponent \(\kappa_0\) can be fixed
independently of the resonance index for fixed \(s,a\).
Only the multiplicative constant can deteriorate with
strength.

Stop the candidate suffix \(x\) at the first word \(w\)
with \(A(w)\le t\). Its length \(m\) is between fixed
positive multiples of \(N\), and \(A(vw)\asymp A(v)t\).
Put \(d_0\) for the dyadic size of the state discrepancy
in (RS23), so there are \(O(1+N)\) possible bins and in
each one the distance is between \(d_0\) and \(2d_0\).
For words with at most \(\theta m\) switches, continue each
by one fixed tail. The shift in state is \(O(A(v)t)\),
negligible compared with \(d_0\). Apply (RS24) with the
initial prefix \(b\). Each possible word costs at most
\(C_\epsilon(t/d_0)^{\kappa_0}\) in angular probability and
has symbolic mass at most \(C_\epsilon t^{d_*}\), by the
pointwise action bound (U25) with bounded end corrections.
Take \(\alpha<1/4\) and \(\theta>0\) small enough that
the binary entropy count of these words is
\(O(e^{\kappa_0 N/4})\). This proves the required saving
on the sparse words.

For words with more switches we explain how to charge a
long run of junction blocks in angular probability. This
is the step that replaces (Q27) at the resonances.

### Revealing the chart as the word is read

For a continuous strictly positive trial predictor
\(Q(p',y)\) of a sign given history and normalized reading,
fix an arbitrarily small tolerance \(\eta\) for its log
probabilities. Use one dyadic bin \(d_0\) at a time.
After a candidate prefix \(v u\), where \(u\) is the part
already chosen from \(w\), reveal history signs until the
three conditions below hold for the revealed prefix \(b_u\):
it extends \(b\), has a sufficiently large fixed minimum
length, and
\[
                    D(b_u)\le \tau A(vu)/d_0.                  \tag{RS25}
\]
Here \(\tau>0\) is a small fixed constant. Use the first
such depth. This rule is nested because \(A(vu)\) decreases.
Reveal any extra initial signs at no charge. At a free step
use \(Q\) with the updated history formed by prepending
\(\overline{vu}\) to the padded revealed history, and the
test scalar obtained by inverting the restriction at \(vu\)
of that padded chart on its target \(T(z)\), clipped to
\([0,1]\).

For any ultimately compatible candidate this is accurate in
log loss within \(\eta\) per digit, apart from a bounded
number of final digits. Indeed the corrected difference on
replacing the true history by the padded one changes by at
most \(C_\epsilon D(b_u)d_0\). Thus in the padded chart the
target and the actual coded point are within
\(C_\epsilon(A(v)t+\tau A(vu))\) of one another.
Division by the actual **padded** cylinder width and clipping
gives an error \(O_\epsilon(t/A(u)+\tau)\).
The normalized continuation charts and their history
arguments differ by an arbitrarily small uniform amount
after the fixed minimum depth. This controls \(\log Q\)
by continuity, choosing the minimum depth and \(\tau\)
first. This use of differences avoids paying the slower
line variation as an absolute position error.

Consider instead prescribing one whole word \(b^*\) of
length \(L\) at this point, with its letters chosen before
revealing any further history signs. Require that the newly
revealed angular prefix at the **end** of this word be
consistent with some completed candidate passing (RS23) in
the given discrepancy bin. The probability of passing this
necessary test, conditionally on the past of this trial,
is at most
\[
                        C_{\epsilon,\tau}(0.51)^{\kappa_0 L},  \tag{RS26}
\]
provided the block begins after \(C_4\alpha N+C_5\) candidate
suffix letters. Here \(C_4\) is absolute and \(C_5\) may
depend on the fixed auxiliary choices. Indeed by this time
\(A(vu)\ll d_0\) and \(D(b_u)\asymp\tau A(vu)/d_0\);
the lower bound follows by the first-crossing rule, since
the initial prefix and minimum length no longer bind.
Use a fixed continuation of \(vub^*\) as representative.
Whenever a newly revealed cell is admissible, its
representative state differs from \(V(z)\) by between
\(d_0/2\) and \(3d_0\), by contraction. In the true history
at some admissible completion its scalar is within
\(C_\epsilon A(vub^*)\) of the target. By (RS25) at the
new end and the corrected difference estimate the same
test, up to a fixed factor, holds on the **whole** new
angular cell. Apply (RS24) conditionally on \(b_u\) to
the fixed representative. The ratio of the widths in
(RS24) is at most \(C_{\epsilon,\tau}(0.51)^L\).
This proves (RS26). It is permissible to discard every
other compatibility test for this upper bound.

In these trials the history is sampled once, and the free
predictions use only the part already revealed plus fresh
independent randomness for the next predicted symbol.
Consequently, conditional on a trial transcript, the
remaining history is distributed according to its ordinary
conditional law at the revealed prefix. This follows
inductively by summing the possible histories in a cylinder:
the free probabilities are constant on that cylinder, and
the forced test retains or discards whole new cylinders.
One can equivalently use the enlarged representative tests
rather than testing existence of a completion.

### The entropy accounting

Use \(h,b,m_\psi,X\) for the entropy, scalar conditional
entropy, mean log probability and mean positive width
cost of an invariant law \(\omega\). Let \(\lambda\) be
the ergodic-decomposition mass on components supported
on the union of phases of the two-block system of RJ.
The trial argument at this paragraph concerns a test
law, not the actual sign probability. By (U24) on the
components with ordinary entropy formula, and by (RS7)
on the remaining components,
\[
 m_\psi+b+d_*X
   \le -c\epsilon_n^2\int_{\rm outside}
                       \omega'(\text{switch})\,d\chi(\omega')
                +\lambda\big(\log2/l+C\epsilon_n^2\big),       \tag{RS27}
\]
where \(\chi\) in the integral denotes only the ergodic
decomposition. In fact an input supported on the phased
block system has entropy at most \(\log2/l\) and
\(\psi-d_*\phi=O(\epsilon_n^2)\) uniformly. Every component
with positive \(b_V\) is supported there, by RJ and the
positive conditional entropy. The others have the ordinary
formula by the rank-three entropy argument.

If \(\lambda=0\) and the switch frequency is at least
\(\theta/2\), the right side is strictly negative.
Use a continuous positive predictor of expected log loss
at most \(b+\eta\) and its empirical neighborhood as in
(RS15), choosing \(\eta\) small enough. Even without
any forced words its trial probabilities give the
required exponential mass saving: the count exponent is
\(b+O(\eta)\), while \(m_\psi+d_* X\) accounts for the
word weight divided by \(t^{d_*}\). This remains true for
the padded predictors above, whose log loss on counted
words differs by at most \(\eta m+O(1)\).

If \(\lambda>0\), first fix a small \(\eta\) compared
with \(\lambda\kappa_0\) and the corresponding predictor.
There exists an absolute positive multiple \(c_6\) of
\(\kappa_0\) such that, on a neighborhood of \(\omega\),
the expected number of compatible words at length \(m\)
in the bin \(d_0\) is at most
\[
                          C_\epsilon e^{m(b+3\eta-c_6\lambda)}.
                                                                  \tag{RS28}
\]
To verify this let \(\mathcal R_L\) be the length-\(L\)
word language of the phased block system, of size at most
\(4l\,2^{L/l}\). Every such \(L\) gives \(\omega\)-probability
at least \(\lambda\) to the corresponding cylinders.
Choose the resonance index large enough that \(\log2/l\)
is at most \(\kappa_0|\log0.51|/8\).
Take \(L\) large after the predictor and \(\tau\) so the
sum of (RS26) over this entire language is bounded by
\(e^{-\kappa_0|\log0.51|L/2}\). Increase \(L\) further so
\((\log2)/L\) is sufficiently small relative to
\(\lambda\kappa_0\). Restrict the empirical neighborhood to
words with frequency at least \(3\lambda/4\) of these
blocks, computed first on periodic completions. Excluding
the last \(L\) starts and the first \(C_4\alpha N+C_5\)
starts leaves at least \(\lambda m/2\) for large \(N\)
if \(\alpha\) is sufficiently small. Some residue modulo
\(L\) gives at least \(\lambda m/(2L)\) disjoint occurrences.
Select \(\lfloor\lambda m/(3L)\rfloor\) of these positions.
There are at most \(2L\,2^{m/L}\) choices of positions by
using the residue classes.

For a fixed choice, use the forced tests at these blocks
and the free predictors elsewhere. The total mass of
passing transcripts, summed over the allowed block words
with **unit weight** on each forced choice, is at most
the product of their summed (RS26) bounds. This follows
by the conditional law on the revealed history and the
fact that free probabilities sum to one. On each ultimately
compatible path the product of the remaining free probabilities
is at least \(C_\epsilon^{-1} e^{-m(b+3\eta)}\), since
discarding the factors on forced blocks only increases a
full predictor product. Integration and summation over
the position lists prove (RS28), for example with
\(c_6=\kappa_0|\log0.51|/12\) after increasing \(L\).
These constants permit choosing \(\eta\) small enough
in advance. Take the resonance index large so
\(\log2/l+C\epsilon_n^2<c_6/2\) in (RS27).
After accounting for the word masses and widths as before
this gives a strict negative exponent relative to \(t^{d_*}\).

The invariant laws with switch frequency at least \(\theta/2\)
are compact. Take finitely many of the resulting empirical
neighborhoods and then one sufficiently small \(\alpha>0\)
for them all. Ordinary empirical sums computed on any
extension differ from periodic averages by \(o(m)\) uniformly
by finite-word approximation. In particular the adjacent
past actually used in the trial need not be stationary.
All stopped lengths are comparable to \(N\). Their polynomial
count and the discrepancy bins therefore cost only a reduction
of the strict exponent. This proves (RS23).

## 9. Recovery on the actual resonant law

**Theorem RA.** At every sufficiently late exact resonance
\(\epsilon_n\) of RJ, the signed scalar at criticality in
**every** prescribed initial chart has an almost sure inverse.
The full fixed-fraction posterior and optimal-success conclusions
(U9) hold. In particular the high-order phase transition (RS13),
the Cantor fiber at the junction, and failure of (U23) coexist
with the ordinary unit-amplitude arcsine law under the actual
input.

It remains to establish the converse to (RS21) in the
stationary and marked limiting sceneries. Work under the
polynomial finite-window domination and almost sure local
finiteness and stretched exponential layer bounds (Q29)
of [the endpoint proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md).
These properties were obtained in the proof of R3 from
(U10), the averaged sibling bound (U20), occupation and
the broad tests (AC18), all valid at every weak strength
independently of the all-input entropy identity.
Use the ascending ancestor notation there: in ancestor \(j\)
the true connecting word is \(u_j\) of length \(j\), the
remaining history is \(p^{(j)}\), the normalized width of
that word is \(W_j\asymp A(u_j)\), and the mass multiplier
is \(1/P_j\), \(P_j\asymp\nu[u_j]\).
The coordinate dilation is \(R/W_j\) with \(R\) bounded
above and away from zero. The new layer is the contribution
of the opposite initial branch.

Fix one eventual endpoint address \(z\) in the present
chart and lift it to \(u_j z\). Countable exhaustion allows
any fixed ancestor as the starting chart. It suffices to
show that the mass near its value from the other branches
is \(O_z(t^{d_*+\beta'})\) at scenery radius \(t=e^{-N}\),
for some \(\beta'>0\). Here the own piece in the starting
chart is any fixed cylinder after which \(z\) is constant.
The other branches in that chart are only finitely many
incompatible cylinders. The layers \(j>J(N)=C_1 N^{1/\rho}\)
cost \(O(e^{-2N})\) by (Q29), taking constants on a fixed
bounded set of the exhaustion and \(C_1\) sufficiently large.
Test the remaining polynomially many layers.

### Uniform distance from the opposite state piece

By the proof of RJ there is \(c>0\) at this fixed resonance
such that
\[
      \operatorname{dist}(x,K_{-i})\ge c\|x-x_*\|
                              \qquad(x\in K_i).
\]
Indeed outside a fixed neighborhood of the junction use
compactness and the singleton intersection. Near the junction
every address must start with its indicated complete block
by compactness of the other cylinder images. The two images
of the cone (RS8) are in separated cones about the directions
(RS9). This proves the inequality.
If \(V(u_j z)\) is within \(C e^{-\alpha N}\) of the
junction, its code must begin with at least \(c_2\alpha N\)
letters made of whole blocks, by the lower bound following
(RS11) on the first departure scale. The eventual tail
\(z\) itself can contribute only boundedly many such letters:
after it becomes constant no run longer than a fixed multiple
of \(l\) occurs in the block language. Thus \(u_j\) must
start with at least \(c_2\alpha N-O_z(1)\) prescribed-language
letters. This has exponentially small probability, uniformly
over \(j\le J(N)\) up to polynomial factors, by the count
\(4l\,2^{k/l}\) and the one-letter probability upper bound
\(0.51\), with finite-window domination. The rate need only
be positive at the fixed parameters. Borel–Cantelli thus
ensures that eventually the state discrepancy in (RS23)
is at least \(e^{-\alpha N}\) for **all** these layers and
all their opposite-branch competitors. Here constants can
be absorbed by starting the estimate with half the exponent.
In the starting chart the corresponding finite list of
incompatible cylinders has strictly positive state distance
from \(V(z)\), since an eventual address cannot represent
any junction or its translated copies.

### Paying for the unit-scale candidate words

Fix a layer and connecting word \(u_j\). Set \(D=A(u_j)\).
Within the opposite initial child take candidate prefixes
\(v\) with \(A(v)\asymp D\), using the first such crossing
or the whole child if its scale is already small enough.
These cylinders partition the opposite child; each has
length \(O(j+1)\). In the notation of (RS23) the target
is \(u_j z\) and the scalar tolerance is \(C D e^{-N}\).
Partition the remaining history into prefixes \(b\) stopped
at \(D(b)\asymp D\), using the angle rather than the scalar
scale for this history cut. For a given \(b\) keep only
those \(v\) for which a continuation could meet the scalar
test for at least one history in \([b]\).
Then **every** kept hull lies within \(C'D\) of the target
in **every** chart with this history prefix, by the corrected
difference estimate preceding (RS24) and the diameter bound.
An enlargement of \(C'\) also permits testing compatibility
with some point in an initial finite continuation cell.

We may keep only pairs \(u_j,b\) for which the broad mass
bound
\[
       \nu\{x:|T_q(x)-T_q(u_j z)|\le C'D\}
                                \le C_M P_j                    \tag{RS29}
\]
holds in at least one chart \(q\in[b]\), replacing \(P_j\)
by a fixed comparable multiple of \(\nu[u_j]\).
Indeed the actual chart obeys it by local finiteness of
the whole scenery on an enlarged bounded window and the
Gibbs lower bound on conditional input laws. The lifted
endpoint is the same scenery point at every level, so this
is a single compact-window bound. The symbolic candidate
prefixes are disjoint. Applying (RS29) at a witness chart
to the entire list therefore gives
\[
                           \sum_v\nu[v]\le C'_M\nu[u_j].
\]
These upper-cover choices depend only on \(u_j,b\), leaving
the finer history free for (RS23).

For the expectation of the mass with the discrepancy and
broad conditions retained, the history window can be
padded after \(C_3(j+N)\) digits, \(C_3\) sufficiently
large, and the scalar tolerance enlarged by a fixed
factor. In fact for any two extensions of that history
the corrected difference changes by \(o(D e^{-N})\),
and the state discrepancy does not depend on the history.
Equivalently use the finite-prefix upper test requiring
the original tolerance for **some** completion, which
implies the enlarged tolerance for all completions.
The candidates \(v\) above depend only on the initial
stopped prefix \(b\) of length \(O(j+1)\). Thus finite-window
domination transfers this expectation to the stationary
law with a polynomial factor in \(N\). The stationary joint
distribution of \(u_j\) and the remaining history is bounded
by a constant times their independent sign laws, by Gibbs
comparison and reversibility. Replacing the conditional
future after each \(v\) by \(\nu\) costs another constant.
Condition on \(u_j,b\) and apply (RS23) to every kept \(v\).
In scenery normalization the resulting bound is
\[
    C(1+N)^{C_4}
      \sum_v\frac{\nu[v]}{\nu[u_j]}\, e^{-(d_*+\beta)N}
           \le C'_M(1+N)^{C_4}e^{-(d_*+\beta)N}.
\]
The same argument handles each of the finitely many
incompatible cylinders in the starting chart using its
own fixed scale and fixed initial angle cut. For an endpoint
first specified in a later fixed ancestor take that
ancestor as the start. The constants can change by
bounded factors at fixed ancestor depth, and the same
polynomial domination holds on the enlarged windows.

Markov at \(e^{-(d_*+\beta/2)N}\), summation over layers
and Borel–Cantelli give the desired extra power, after
decreasing it once more for the polynomial number of
layers. Interpolate between the radii by monotonicity.
Take the countable family of eventual codes, fixed ancestors
and window bounds. This establishes the claimed estimate
simultaneously at all the required landmarks.

### The record comparison

An own endpoint cylinder has two-sided ball mass comparable
to \(t^{d_*}\) at its endpoint by the repeated-word estimate
in §8, all on its inward side. We have just bounded all other
contributions by a strictly higher power. This also excludes
two distinct eventual codes for the same endpoint, since
the other occurrence would furnish comparable mass in a
different piece. Together with the deterministic necessity
(RS21)–(RS22), the full conclusion of (Q25) follows.
In particular its orientation is detected, and the charge
formula (O12) follows by the same endpoint radius division
with the extra power on all other contributions.

The remainder of [the rank-three proof §5](check-universal.md)
uses the lag action, the landmark cross-ratio, conditional
center uniqueness and the terminal matching exclusion.
The action estimate (U25) on concrete codes needs no
all-input entropy formula. It is obtained by subtracting
the constant-history action, summing the strictly positive
lag coefficients and charging the higher-order remainder
to switches. Here \(3r-a^2\sigma>0\) and \(\sigma<r\)
with fixed margins. The large-charge ancestors on a
compact window are finite in number by (Q29) and (O12).
The single-switch gap (O13) then identifies the successive
opposite landmarks, and (U17) distinguishes their charts
since \(s<1/4\). The remaining center uniqueness and trial
estimates use only (U10), (U19)–(U20), the broad bound
and the marked law domination, already available.
Consequently the saturation contradiction of U §6 applies
with the endpoint proof here in place of (Q27)–(Q32).
This finishes RA. In particular high-order moments can
detect the resonant branching even though the leading
typical critical decoding curve itself does not change.

## 10. An unlimited hierarchy of visible and silent resonances

The integer sequence in RJ is only the shortest example.
There are resonances with arbitrarily long return words
even at a **fixed initial run length**. They show that a
kink in the high-order moment spectrum detects some state
resonances sharply but is not necessary for resonance.

Fix the same three-state critical branch. For \(m\) large
and **any** \(M\ge0\) use
\[
       w=+\, -^m (+-)^M,\qquad l=m+1+2M .
\]
At a unique sufficiently weak strength \(\epsilon_{m,M}\)
the state \(V(w^\infty)\) has first coordinate zero.
Define
\[
     b_M=\frac23-\frac16\,4^{-M},\qquad
     s_0=2s,\qquad
     A_0=\sum_{\substack{j\ge1\\ j\ {\rm odd}}}
                     (3\cdot2^{-j}-a^2s_0^j)>0.
\]
Then uniformly in \(M\),
\[
                 \epsilon_{m,M}^{\,4}
                 = \frac{2b_M}{V_0}2^{-m}(1+o(1)).             \tag{RS30}
\]
Every such strength has the exact single junction and
all the statements of (RS7), (RS10), (RS11), (RS13) and RA
with this \(w,l\), with the following adjustments:
the comparison of the two exponents in (RS6) can now go
either way, and (RS14) is replaced by the transition test
below. In particular the countable collection for each
fixed large \(m\) consists of distinct strengths, since
\(h_V=\log2/l\) distinguishes them.

### The longer junctions

Indeed the scalar displacement of \(w^\infty\) from its
inner endpoint is
\[
        W_{+-^m}(\varnothing)\,
                    T_{\overline{+-^m}}\big((+-)^M w^\infty\big).
\]
At strength of order \(2^{-m/4}\), the width is
\(2^{-m-1}(1+o(1))\). The second factor equals
\(b_M+o(1)\) uniformly: in the limiting binary map the
alternating prefix contributes \(\tfrac23(1-4^{-M})\),
and the remaining value is \(4^{-M}(1/2+o(1))\).
Uniform convergence of the normalized charts gives the
same estimate at these strengths. Comparing with (R1)
proves existence and (RS30). Uniqueness follows by applying
(R2) to \(w^\infty,-w^\infty\); all zeros cross with strictly
negative derivative.

At this strength write \(x_*=V(w^\infty)\) as before.
The addresses made by arbitrary concatenations of \(w,-w\)
give the same state. At every interior position of either
block the current digit reappears within the next three
positions. Indeed the only possible long run after an
opposite digit is the initial constant run following the
block's very first sign, and that starting position is
excluded. At the penultimate position the following opposite
sign can be repeated by the start of the next block,
but then its second sign is the required return. At the
final position the first two signs of the next block
contain both choices.
Thus the normalized first coordinate at every nonboundary
position stays a fixed distance from the midpoint, by the
binary limit and the uniform convergence of charts. This
claim concerns the tails of infinite block concatenations.

For an arbitrary address starting at the junction scale,
match a block concatenation to it by choosing the orientation
at each boundary to match its next digit. If it diverges,
the first split is necessarily at an interior position.
There the reference tail has the just-proved uniform margin
from the midpoint and the other tail begins in the opposite
sign. Thus their state discrepancy has horizontal magnitude
at least \(c\epsilon_{m,M}\) and vertical magnitude
\(O(\epsilon_{m,M}^2)\). Pull back through the common digits
using the invariant secant cone. This proves (RS8) uniformly
in \(M\), also for intermediate displacements before any
common initial run in the matched words.

Any state in \(K_+\cap K_-\) is within the scalar overlap of
size \(O(2^{-m})\), by (RS30). Consequently both of its
addresses match the first \(m-O(1)\) signs of the respective
blocks, by the departure bound. If the displacement from
\(x_*\) is nonzero, the matched secants just obtained,
followed through those initial letters, give the two
incompatible slopes of (RS9). The intersection is therefore
the singleton. At the junction any differing first branch
must be one of the two orientations. A departure *within*
a block is impossible at this state by invertibility and
the same interior-position margin. Hence every junction
address is a concatenation of complete blocks. This proves
(RS7) and the dendrite result. In (RS10) the first-order
dimension excess now uses \(V_0\epsilon_{m,M}^4/2\)
in place of \(2^{-m-1}\).

The same lower separation from the junction at a first
block departure is positive for the fixed \(m,M\), so the
pressure and local-mass proof of (RS13) applies.
For RA the phased language has the same bound
\(4l\,2^{L/l}\) at length \(L\), and the angular savings
use the fixed small upper bound for
\(\log2/l+C\epsilon_{m,M}^2\), valid uniformly in \(M\)
for large \(m\). The constants at a particular endpoint
and the eventual separation thresholds need only be finite
for each fixed pair \(m,M\). This transfers the actual
arcsine law without asserting a uniform convergence rate
in the two integers.

### Which resonances produce a kink?

Write \(B_{\rm ret}(d)\) for the block pressure on the
left of (RS11) at exponent \(d\). The exact test and its
asymptotic form are
\[
 \begin{split}
  \tau_\mu\text{ has a kink at a finite }q>1
       &\quad\Longleftrightarrow\quad B_{\rm ret}(d_*)>0,\\
  B_{\rm ret}(d_*)&=\log2-4 A_0 M\epsilon_{m,M}^2+
             O(\epsilon_{m,M}^2+M\epsilon_{m,M}^4).
 \end{split}                                                     \tag{RS31}
\]
Indeed the pressure ratio \(\tau_0(q)/q\) increases strictly
to \(d_*\) by the variational identity, using the constant-sign
minimum of the negative log probability divided by negative
log width. This latter fact follows from the action estimate
(U25) directly by averaging truncated paths or integrating
the positive lag expansion, with no conditional entropy term.
The block pressure increases strictly in \(d\).
Thus its root \(d_R\) lies below \(d_*\) exactly under the
displayed test, proving the equivalence via (RS13).

At lag \(j\), the number of unequal pairs per block,
averaged under **any** stationary block process with its
phase randomized, is \(2M1_{\{j\ {\rm odd}\}}+O(j)\).
Only windows crossing one of the boundedly many interfaces
between the alternating run, constant run and adjacent blocks
need correction; the same bound holds when \(j\) exceeds a
run length. Use the lag coefficients of (U25) in the
potential \(\psi-d_*\phi\), normalized to vanish at either
constant fixed point. Their order-two coefficients at the
limiting heat step are \(3\cdot2^{-j}-a^2s_0^j\).
Changing to the current step and \(d_*\) alters them by
\(O(\epsilon_{m,M}^2\,j\,0.52^{j-1})\) before multiplication
by \(\epsilon_{m,M}^2\). The higher-order remainder costs
\(O(\epsilon_{m,M}^4(1+M))\) per block by summing distances
to a switch. Summing the lag errors gives the same leading
potential integral
\(-4A_0 M\epsilon_{m,M}^2\) up to the stated error for every
stationary block law. Its largest possible entropy per block
is \(\log2\), attained by independent fair choices. The
variational formula proves (RS31).

For example, when \(M2^{-m/2}\to T\in(0,\infty)\), (RS30)
and (RS31) give the transition value
\[
                T_*=\frac{\log2}{4 A_0}\sqrt{\frac{3V_0}{4}} .
\]
There is a kink eventually when \(T<T_*\) and none when
\(T>T_*\). The same respective conclusions apply at
\(T=0\) and \(T=\infty\); at equality the exact pressure
test remains available. Thus there are true junctions with
positive full-state fiber dimension for which **the whole
positive-order branch \(q>1\) stays analytic** and agrees
with the ordinary pressure formula from the nonresonant
case. Silence here means absence of a competing linear
branch; it does not identify the numerical spectra at
different strengths with one another.
