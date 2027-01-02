# Moving windows, conditional escape and the cost of tracking a path

The [confinement test H6](rigiditycuts.md) controls a fixed trap.
Here the trap can move arbitrarily, or be chosen from the entire
observed record. In the latter version a uniform positive likelihood
floor on the sites is used. The cost is independent of the largest
stationary atom. In particular a stationary tail dispersed among
extremely many rare preparations cannot make the constant disappear.

## 1. Setting and theorem

Consider the one-time torus experiment with a finite spanning
likelihood alphabet. Assume a countable stationary directed realization
with a common bounded jump and separation in \(n<d\), where \(d\) is
the visible lattice rank and both quadratures of its generators are
measured. The same proofs work for the signed-join chart experiment
on the fixed finite schedule of
[R1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md) witnessing the rank
surplus. In that case sample schedule labels independently with
fixed positive weights and initially keep them unobserved. They are
still part of the available word tests. Write \(X_t,Y_t\) for the
hidden site and observed letter respectively.

**Theorem M.** There are constants \(c,b,C>0\) and for every integer
\(r\ge1\) a block length \(L=L(r)\le C\log(2+r)\) with the following
property. At the start of each of \(m\) consecutive length-\(L\)
blocks prescribe any set \(F_j\) of at most \(r\) sites. Then
\[
       \Pr\{X_{jL}\in F_j,\ 0\le j<m\}
                    \le \exp[-c(2+r)^{-b}m].
                    \tag{M1}
\]
The same bound holds for nonoverlapping blocks separated by arbitrary
waiting times. No likelihood floor is required.

If every hidden likelihood is bounded below by a common
\(\epsilon>0\), then with possibly different \(c,b\),
\[
       \Pr\{X_{jL}\in F_j\ (0\le j<m)\mid Y_{\mathbb Z}\}
                    \le \exp[-c(2+r)^{-b}m]
                    \quad\text{almost surely}.
                    \tag{M2}
\]
This holds simultaneously for all the choices in (M1). Thus the
sets in (M2) may be chosen by any rule using the full observed
record, even noncausally. The constants are common at fixed test
data, geometry and floor. Independent positive refreshing of a
finite likelihood alphabet gives the floor while preserving the
linear span. It changes the posterior under consideration.

## 2. A block test uniform in the exterior

We use alternating pairs as in
[AC5–AC9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md), with a fixed
surplus \(D>V_*\). We make all halves of an alternating pair have
fixed lengths independent of the labels and summands. In the mixed
case pad the propagated \(W_i\)'s on the right with blank steps to a
common length, then use their formal adjoints on the other side.
This leaves the orthonormal columns unchanged. Choose the finite
signed joining step after this choice. In the single-step torus case
use the character shifts of AC §4, padding each elementary path from
zero to \(p\) to a common length with initial blanks, taking the
reverse shifts of common length and the common-length loops there.
Thus the pointwise selector identities persist. Equivalently pad
each shorter \(W_i\) on the right and each shorter \(T_i\) on the
left, since \(T_i W_j1=\delta_{ij}1\). Keep a one-tick join between
pairs. The surplus concerns the bound on sites within two half-lengths
plus one jump. It persists under this padding.

For \(k\) alternating pairs the continuum stationary mean matrix
\(H_k\) has size \(D^k\) and least singular value at least \(2^{-k}\).
Use \(q=Qk\) blank jumps before and after the alternating list,
integrating their schedule labels. Let \(L\) be the total number of
jumps, at most \(C_0 k\). A block records its initial emission and
each crossing with its schedule label, ending just before the next
block's initial emission. The blanks leave room at both ends. Every
matrix entry is a linear statistic of the recorded block law. Its
coefficients, including inverse schedule weights, are bounded by
\(C_1^k\). This follows by expanding the fixed finite lists and
the joins in the likelihood alphabet. The integrated blanks cost
no coefficient growth.

For the continuum, condition on any nonnegative left and right
boundary data having positive masses. In particular these can
include arbitrary observed data outside the block and fixed schedule
labels there. The block matrix of conditional means has least
singular value at least \(2^{-k}/2\) for \(Q\) sufficiently large.
Indeed normalize each boundary to a probability. Propagating each
through the \(q\) blanks with the averaged heat operator gives a
density within \(C e^{-c q}\) of the unit in \(L^2\), uniformly
by one heat smoothing and the centered contraction. For each
internal entry, its operator norm is at most \(C_2^k\), so the
unnormalized scalar error is \(O(C_2^k e^{-c q})\). The normalizing
mass is \(1+O(e^{-c q})\) by the same bound for the ordinary blank
list. Multiply the entry error by \(D^k\) to bound the operator-norm
error. This proves the claim, also for integrals over boundary pairs
by the same uniform closeness to \(H_k\).

On the hidden side, condition on the prescribed tube event in (M1)
and any observed data outside this block. With arbitrary exterior
data obtained by fixing some letters and schedule labels or
integrating them out independently, the conditional weight inside
the block has an initial row supported on \(F_j\) and an arbitrary
terminal column. Both are independent of the matrix indices. For
each fixed tuple of intermediate cut sites, the contribution to the
matrix is an outer product. In particular the conditional matrix
has rank at most
\[
                  r\,V(q+L_0)\,V_*^{k-1},
                  \tag{M3}
\]
where \(L_0\) bounds the first half. The initial row and terminal
column remain in the first and last factors. A scalar normalization
does not change rank. This argument also permits any prescribed
time-dependent site restrictions **inside** the block, since the
halves have fixed lengths and these insertions are independent of
the indices.

Choose \(k=\lceil K\log(2+r)\rceil\) with fixed \(K\) sufficiently
large. Polynomial packing and \(D>V_*\) make (M3) strictly smaller
than \(D^k\). The conditional hidden and continuum block laws
therefore have total variation distance at least
\(2^{-k}/(4D^k C_1^k)\). By Cauchy–Schwarz their Hellinger affinity
\(\sum\sqrt{p_i q_i}\) is at most \(1-\alpha_r\), where
\(\alpha_r\ge c_3 (2+r)^{-b_3}>0\). The comparison is required only
where both conditioning events have positive probability.

## 3. Multiplying the deficit

Let \(T\) denote a fixed tube event in (M1) with positive mass.
Reveal the recorded blocks in time order, including the schedule
labels. The law given \(T\) and the original law have affinity at
most \((1-\alpha_r)^m\). In fact for each common prefix the
conditional affinity of the next block has the bound of Section 2.
Sum the square roots of the products of the two joint probabilities
over the last block first and iterate, giving the stated power.
Gaps and unrecorded blocks are simply integrated out.
On the other hand the original law dominates the law given \(T\)
times \(\Pr(T)\), so their affinity is at least \(\sqrt{\Pr(T)}\).
This proves (M1).

## 4. An erasure experiment preserving the actual posterior

For a finite alphabet of cardinality \(a\) choose \(0<\eta<1\) so
small that replacing each likelihood \(p_i\) by
\[
                        p_i'=(p_i-\eta/a)/(1-\eta)
\]
gives nonnegative likelihoods on the hidden model. On the continuum
we only require nonnegative kernels
\(K_{s/2}M_{p_i'} K_{t/2}\) for all scheduled neighboring times.
This holds by taking \(\eta\) small. Indeed before subtraction the
kernels are uniformly strictly positive by positive heat kernels
and \(\int p_i\,d\mu\ge\epsilon\), and the subtracted kernels
are uniformly bounded on this finite time list.

At each tick independently mark an erasure with probability \(\eta\).
At unerased ticks produce \(Y\) using \(p'\). At erased ticks produce
the ordinary \(Y\) uniformly and independently, and additionally
produce a test letter \(Z\) with the original likelihood \(p\).
The joint law of \(X,Y\) is exactly unchanged. All extended observed
laws agree in the two models, since at any tick only a single
nonconstant likelihood is used. For the mixed experiment reveal
the schedule labels just on the test blocks. The continuum may use
signed pointwise \(p_i'\). Split each heat gap into two halves and
place the product kernels above between those half-time cuts, with
exterior half-steps paired against \(1\). This gives nonnegative
exterior boundary data even with continuum zeros. At a blank prefix
or suffix boundary one may use up the adjacent bounding heat step
to finish the exterior half-step, leaving at least \(q-1\) entire
blank steps on either side for the estimate in Section 2. The
boundary estimate is uniform in the schedule on those two bounding
steps, whose labels carry no coefficient in a blank expansion.

Condition now on the ordinary record, initially in a finite interval
containing the test blocks, and on the erasure choices in those
blocks. A fully erased block has no informative ordinary observation
in it. Reveal its test record \(Z\) and schedule labels. Conditional
on a given prefix of such reveals, the comparison with and without
\(T\) is exactly the comparison of Section 2. All earlier and later
data contribute nonnegative exterior factors. Therefore
\[
          \Pr(T\mid Y,\text{erasures})
                    \le (1-\alpha_r)^{2M},
\]
where \(M\) is the number of fully erased test blocks. In this
formula the conditional laws agree by exact all-word equality
before imposing \(T\), including the masks and revealed test letters.

Given \(X,Y\), erasures are independent with probabilities
\(\eta/(a p_{Y_t}(X_t))\ge\eta/a\). Thus the indicators of full
erasure in disjoint blocks are conditionally independent, each with
probability at least \((\eta/a)^L\). Averaging the last bound over
erasures given \(Y\) yields
\[
 \Pr(T\mid Y)\le
   \left[1-(\eta/a)^L\big(1-(1-\alpha_r)^2\big)\right]^m .
\]
The exponent is polynomial in \(2+r\) since \(L=O(\log(2+r))\).
Increasing the exterior finite interval to the whole record and
using conditional expectation convergence proves (M2). Countably
many sets and times give the simultaneous claim.

## 5. Entropy at every fixed spatial resolution

For any partition of the sites into cells of cardinality at most
\(r\), write \(C_t\) for the cell of \(X_t\). Under the floor
hypothesis, the largest posterior mass of any cell string
\((C_0,\ldots,C_{N-1})\) is bounded by
\[
             \exp[-c(2+r)^{-b}\lfloor N/L(r)\rfloor] .
             \tag{M4}
\]
This follows by subsampling the proposed string. The partition may
change with time and may even be designed using the record. A ball
of radius \(R\) contains at most \(C(1+R)^n\) sites, so this also
bounds the chance of tracking a path to any fixed error \(R\) for
all \(N\) ticks. The estimate applies to an entire library of
proposed paths by summation. It continues to hold with a smaller
rate if a sufficiently small positive fraction of tracking errors
is allowed. Indeed among the sampled times omit any fraction
\(\beta\) of tests, at cost at most \(\exp[m h_2(\beta)]\)
for \(0<\beta<1/2\), with \(h_2\) binary entropy in nats.
Choose \(h_2(\beta)<c(2+r)^{-b}(1-\beta)\) and allow a fraction
less than \(\beta/(2L)\) of errors on the original string.

In particular even at \(r=1\) there is a positive lower bound on
the conditional entropy rate independent of the stationary masses.
More directly, the lower local dimension of the posterior on
future hidden paths in the metric \(e^{-\lambda j}\), with \(j\)
the first differing tick, is everywhere on its support at least
\(c\,3^{-b}/(\lambda L(1))\), almost surely in the observed record.
This conclusion is specific to the strict dimension surplus and
floor. The [earlier entropy theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/hidden.md)
applies without either restriction but its quantitative lower bound
depends on the size of a stationary atom.

## 6. Tracking the coefficients without tracking the sites

Now record just the local transition and likelihood arrays seen
along the walk. Use integer addresses with finite displacement
list, after scaling and rounding a separated placement if needed.
Write \(c(x)\) for the vector of all \(P_s(x,x+e)\) and likelihoods
at the address \(x\), using zeros at empty addresses. Put
\[
            \mathcal A_L(x)=(c(x+z))_{\|z\|_\infty\le A L}
\]
with the rounded jump bound \(A\). These arrays may be identical
at arbitrarily many sites.

**Theorem M′.** There are constants \(\delta,\xi,C>0\) and an
unbounded sequence of block lengths \(L\) with bounded successive
differences, determined by the same fixed data as in Theorem M,
with the following property. At each time \(jL\), \(0\le j<m\),
allow a library of at most \(e^{\xi L}\) arrays, each with sup-norm
tolerance \(\delta\). Write \(T\) for the event of matching a library
array at every one of these times. Then
\[
               \Pr(T)\le \exp[-e^{-CL}m]
               \tag{M5}
\]
for all large \(m\) at each such \(L\). Under the floor assumption,
for almost every record, simultaneously for all choices of libraries
and all large \(m\) at each such \(L\),
\[
               \Pr(T\mid Y_{\mathbb Z})\le \exp[-e^{-CL}m].
               \tag{M6}
\]
The threshold in \(m\) in (M6) may depend on the record and \(L\).
The constants do not. One may choose the libraries as functions of
the record. For example, the posterior on the sequence of arrays
seen at block starts, quantized to cells of diameter \(\delta\),
has an exponential upper bound on its largest atom at every fixed
large block scale in this sequence.

The main issue compared with the
[static pattern test](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction2.md)
is that an arbitrary terminal weight from conditioning on other
blocks can magnify tiny transition coefficients. An absolute
matrix approximation before normalization need not survive.

### 6.1. Relative approximation on individual paths

Use the fixed-length tests of Section 2 with even \(k\), so both
ends of the alternating factorization carry **row** indices.
Now \(L=C_4 k+O(1)\) independently of the application, with \(Q\)
fixed. We first prove that the affinity deficit of Section 2 remains
at least \(e^{-C_5 L}\) for a block restricted to its library and
the good-path condition below. The constant \(C_5\) may be taken
independent of all thresholds below, by allowing half of the
singular-value lower bound for approximation error. Use a weak
positive readout with a uniform floor for this proof, which is
always available for (M5) by refreshing. For (M6) use the actual
readout with the hypothesized floor.

Assign each matching initial site to one covering center. A path
step is marked small if the center's transition entry along that
step at its relative address and schedule label is less than
\(\tau\). A good block has at most \(\alpha L\) such steps, with
\(\alpha>0\) small. Take \(\delta<\tau/2\). Every marked step
has actual probability less than \(2\tau\). Conversely on an
unmarked step the true entry is at least \(\tau/2\).

For a fixed initial group and tuple of relative cut displacements,
the test factors still alternate in indices. Keep also the count of
small steps in the row factors and that in the column factors, then
sum only pairs satisfying the good condition. This costs at most
\((L+1)^2\) in rank. The row side can depend arbitrarily on the
initial site, including both exterior weights and the transition
probabilities in the two buffers. The column side contains only the
blocks between prescribed cuts. Expand each of its path monomials
in the differences from the center's table, retaining every small
transition exactly as a variable and retaining at most
\(\lfloor\alpha L\rfloor\) further differences in all other factors.
One can use the raw likelihood entries by expanding the statistic
in the finite observation alphabet before doing this operation.
There are at most \(2L\) factors. For a nonzero path, the ratio of
a difference to the actual entry is bounded by
\(\zeta=\max(2\delta/\tau,\delta/\epsilon)\), where \(\epsilon\)
is the readout floor. A center entry divided by the actual entry
is at most \(1+\zeta\). Zero-probability transitions are small and
retained exactly. Thus the discarded absolute error is bounded by
\[
            2^{2L}(1+\zeta)^{2L}
                   \zeta^{\lfloor\alpha L\rfloor+1}
\]
times the true unsigned path weight. Schedule weights are kept
unchanged. After summing paths against any nonnegative exterior
weights this is still a bound relative to the actual normalizing
mass of the good-block event, apart from the maximum absolute
coefficient of the test. The latter and the conversion to operator
norm cost only \(e^{O(L)}\). Taking \(\delta/\tau\) and \(\delta\)
sufficiently small after fixing \(\alpha\) makes the normalized
error at most \(2^{-k}/4\), including arbitrary boundary data.

### 6.2. Rank of the retained matrix

There are at most \(V(q+L_0)V_*^{k-1}\) relative cut tuples if the
ball bounds are taken for the full rounded lattice boxes. Use this
lattice packing bound when selecting \(D>V_*\), enlarging the fixed
test if necessary. For each group and tuple the retained column
monomials are common functions of the starting site. Each uses at
most \(2\alpha L\) variables. In chronological order their relative
addresses have total successive \(\ell^1\)-displacement at most
\(n A L\), counting the first displacement from the start. Intervening
row blocks contribute only their allotted maximum displacement.
Thus the number of monomials is at most
\[
      \sum_{h\le 2\alpha L} C_6^h
                   \binom{\lfloor nAL\rfloor+nh}{nh}
                \le \exp[O(\alpha\log(1/\alpha))L+o(L)] .
\]
The factor \(C_6\) counts variable types and displacement signs.
For each monomial its coefficient as a function of column indices
is independent of the starting site, so pairing against all row
factors costs one rank. The total rank is bounded by this count
times the number of libraries' centers, the number of tuples and
the polynomial cost of the two small-step counts. Choose
\(\alpha,\xi\) small enough that it is less than \(D^k\) for all
large even \(k\). The relative approximation and the continuum
lower bound now give the claimed affinity deficit. These estimates
also apply if the grouping of the initial sites is any fixed
partition subordinate to the library.

### 6.3. Removing the good-block condition

For any prescribed subset of block indices require a library match
and the good condition there, imposing no conditions elsewhere.
Sections 3–4 give an upper bound \(\exp[-a_L h]\) for this event
when the subset has \(h\) indices, both unconditionally and under
the posterior in the floor case. Here \(a_L=e^{-C_7 L}\) with
\(C_7\) independent of the threshold \(\tau\). Indeed the only
additional cost is the fixed erasure probability per tick. The
good-block event can use schedule labels because the erasure masks
are conditionally independent also given the full schedule and
the hidden path. Exterior restrictions on the other blocks still
give nonnegative hidden boundary weights. Inside a tested block
only the prescribed library and its own good condition apply.

Set \(u_L=e^{-(2C_7+2)L}\). For all large \(L\), the union bound
over subsets omitting at most \(u_L m\) indices, using binary
entropy as in Section 5, gives at most \(\exp[-a_Lm/2]\).
Every other matching trajectory has more than \(u_Lm\) blocks
containing over \(\alpha L\) actual crossings of probability
less than \(2\tau\). This event \(B_m\) no longer depends on
**any** library. At each tick conditionally on the previous
trajectory the probability of such a crossing is at most
\(2\tau V(1)\), also for the independent schedule. Thus the
conditional probability of such a block is at most
\(p_L=2^L(2\tau V(1))^{\alpha L}\). Choose \(\tau\) so small that
\(p_L\le u_L/(4e)\) and then fix \(\delta\) as in Section 6.1.
The union bound over subsets of \(\lceil u_Lm\rceil\) blocks
gives \(\Pr(B_m)\le4^{-\lceil u_Lm\rceil}\). Markov's inequality
and summability therefore give
\(\Pr(B_m\mid Y_{\mathbb Z})\le e^{-u_Lm/2}\) eventually almost
surely. This is uniform over all libraries.

For the remaining posterior bounds it suffices to handle a
countable collection of libraries. Enlarge the tolerance by a
factor of two in the proof and approximate centers by rational
ones, first decreasing the stated \(\delta\) accordingly. Take
the first covering center for each site. This proves (M5)–(M6).

## 7. Removing visible holding and changing the transition law

A moving-tube bound on the original chain would appear to permit a
nearly deterministic trajectory if its timing carries sufficiently
many random bits. There is an obstruction even after stripping out
that source of randomness.

Work at one time with the exact torus selectors. Suppose the hidden
readout uses a finite coloring with diagonal projections
\(D_1,\ldots,D_a\), so \(\sum D_i=I\), \(D_iD_j=\delta_{ij}D_i\),
and their linear span is precisely the measured hidden letter span.
Ordinary deterministic color emissions and any fixed invertible
noise channel applied to them are examples. The corresponding
continuum letters need not be projections. For a transition \(R\)
write
\[
       \mathcal B(R)=\operatorname{span}
                \{ D_i,\ D_i R D_j:1\le i,j\le a \}.
\]

**Theorem M″.** Let \(B\) be a stochastic transition with
\[
                  B\in\mathcal B(P),\qquad
                  P\in\mathcal B(B).
                  \tag{M7}
\]
Then the moving-tube bound (M1) holds for a walk with transition
\(B\), started at \(\pi\) or at any probability proportional to
\(\pi D\) for a nonnegative diagonal color function \(D\).
The constants can depend on the fixed conversion coefficients.
Stationarity for \(B\) is unnecessary.

**Proof.** Use a fixed-length alternating selector matrix with \(k\)
pairs, identity continuum mean, and with one extra initial blank
\(P\). Denote its length by \(L=O(k)\). On the continuum the
matrix on the constant column is the identity **pointwise**.
Under the ordinary \(B\)-walk, reveal the hidden colors at each
tick as observations for this proof. They do not need to be
observed in the original experiment.

For any previously revealed color string, the unnormalized row at
the next tick can be expressed by a finite signed combination of
ordinary \(P\)-past lists, starting at \(\pi\). Indeed expand each
\(B\) by (M7), use the stated initial density and multiply adjacent
diagonal projections before applying any word identity. This leaves
at most one diagonal letter per tick. Concatenation with the
initial blank of the \(P\)-selector is legal. Hence the normalized
row applied to the \(P\)-selector gives exactly the identity matrix.
The total coefficient cost of this **past** conversion never enters
the estimates. No matching rule for simultaneous products on the
continuum is inferred.

For the next block convert each \(P\) of the selector into the
corresponding expression in \(B\) by (M7). Collapse adjacent
projections. Some terms have fewer than \(L\) transitions. Append
enough blank \(B\)'s on the right to bring the number to \(L+1\),
leaving room for the last emission. This gives a matrix of
statistics of the next \(L+1\) color observations with coefficients
at most \(C^k\). On the unrestricted conditional \(B\)-law its mean
matrix is still the identity, by stochasticity of the added blanks.

Under a prescribed tube at the starts of the \(B\)-blocks, the two
exterior factors are an initial row supported at at most \(r\)
sites and an arbitrary terminal column. Right padding therefore
cannot be removed. To count rank, before padding mark every \(B\)
in the expansion by a common variable \(z\). At each fixed \(z\)
the original alternating factorization holds, with a matrix of
propagation at most one in place of each \(P\). Its support uses
the original \(P\)-edges and holding by the first inclusion in
(M7). Thus the rank with **any** terminal column is at most
\(r V(1+L_0)V_*^{k-1}\). For the terms using exactly \(l\) jumps
use the terminal column prefixed by \(B^{L+1-l}\), and extract the
coefficient of \(z^l\) by \(L+1\) scalar evaluations. Summing over
\(0\le l\le L\) costs at most an additional factor \((L+1)^2\).
This is a single polynomial factor for the entire block. Counting
the clocks separately at every cut would not suffice.

Taking \(k\) a large multiple of \(\log(2+r)\) gives deficient rank.
The variation and affinity arguments of Sections 2–3 complete the
proof. For intervening unobserved \(B\)-steps the initial signed
conversion is still valid by the first inclusion in (M7).

**Applications.** Let \(h_i\in[0,1)\) and \(H=\sum_i h_i D_i\).
If \(P=H+(I-H)B\), so the geometric holding probability depends
on color, then (M7) holds. The measure proportional to \(\pi(I-H)\)
is stationary for \(B\), and the theorem applies directly to this
stationary skeleton. Another example uses strictly positive factors
\(c_{ij}\) with
\[
              B=\sum_{ij}c_{ij} D_i P D_j
\]
whenever the displayed matrix is stochastic. The reciprocal
factors give the inverse conversion.

In particular for a fixed finite-width tube, **every** length-\(N\)
trajectory through these width-bounded cells has probability at
most \(C e^{-cN}/\pi_x\) under \(B\) started at \(x\), by (M1)
under \(\pi\). The same bound times the library size holds for
a union over prescribed cell trajectories. Thus the following
combination is impossible even with arbitrary stationary tails.
Along lengths tending to infinity there are starts \(x_N\) with
\(\pi_{x_N}\ge e^{-o(N)}\) from which the stripped walk has
probability \(e^{-o(N)}\) or greater of following one of
\(e^{o(N)}\) prescribed cell trajectories. Internal branching
inside each cell is unrestricted.

For instance, order a strip by a level coordinate, with boundedly
many sites over a level. Suppose the walk after removing color
holds has a prescribed outward level successor, with probability
at least \(1-o(1)\) uniformly at large levels in one outward lane,
where this bound includes staying in the lane. Suppose also there
are arbitrarily distant starts in that lane of mass
\(e^{-o(\text{level})}\) or greater. Starting at such a level and
following the outward prescription for that many steps contradicts
the theorem. The levels can have completely irregular transition
tables and the original holds need not become small.

## 8. What the tracking estimates leave open

The preceding obstructions test three different kinds of coding.
Randomization among finitely many copies of a deterministic spatial
route does not defeat (M1). Coding that uses many sites but visits
only a small prescribed library of local coefficient tables fails
(M5), even if the libraries change arbitrarily between blocks.
For a fully visible finite coloring, timing supplied by geometric
holds does not defeat (M7). In contrast, stochastic motion with
high path entropy through complicated tables can pass these
necessary conditions. The constants at large spatial resolution
may decay as a high inverse power. They do not contradict the
escape rates of general bounded-jump walks. I have neither a
countable exact realization below \(d\) nor an unconditional
impossibility proof.
