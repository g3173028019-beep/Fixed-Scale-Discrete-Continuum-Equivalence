# Exact Lipschitz budgets from robust entropy of meetings

Let \(T:X\to X\) be continuous on a nonempty compact metrizable space.
All logarithms are natural. For \(E\subset X\), let \(h_B(E)\) be Bowen's
variable-length entropy for the forward dynamics, with the convention
\(h_B(\varnothing)=-\infty\). No invariance of \(E\) is required.

For a list \(t=(t_1,\ldots,t_k)\) of nonnegative integer times, allowing
repetitions, and \(f\in C(X,\mathbb R)^k\), put
\[
 Z_t(f)=\{x:f_i(T^{t_i}x)=0\quad(1\le i\le k)\},
 \qquad
 H_k=\sup_{t,f,\delta>0}\ \inf_{\|g-f\|_\infty<\delta} h_B(Z_t(g)).
 \tag{C1}
\]
The components may be perturbed independently even at equal times.
Set \(H_0=h_B(X)=h_{\rm top}(T)\). The nonnegative terms of this
nonincreasing sequence end at the maximal number \(D=D_*(T)\) of
[stably meeting slots](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/stable.md), possibly
infinite. A ball without an empty zero set is exactly a witness
to a stable meeting, and deleting a slot can only relax its conditions.

**Theorem C.** For every \(a>0\),
\[
 \boxed{\quad Q_T(a)
 =a\min_{\rho:\ \operatorname{Lip}_\rho T\le e^a}\dim_H(X,\rho)
 =\sup_{k\ge0}\{ak+H_k\}.\quad}                                    \tag{C2}
\]
All compatible metrics are admitted. One compatible \(d_0\) gives
minimizers for **every** \(a>0\) through
\[
 d_a(x,y)=\sup_{j\ge0}e^{-aj}d_0(T^jx,T^jy).
 \tag{C3}
\]
These metrics are compatible by uniform decay of the tail and the
time-zero term. The Lipschitz bound follows by shifting the supremum.
When either \(H_0\) or \(D\) is infinite every admissible dimension is
infinite. Otherwise (C2) is a finite maximum with integer slopes between
zero and \(D\).

The new issue in proving the upper bound is that different zero sets
pay different entropy costs. The common-horizon argument of
[RL](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-light.md) pays the full entropy
even for the most expensive patterns. We use a variable horizon on
each of countably many sets of points distinguished by their complete
lists of exact contacts. A finite subcover fixes all relevant horizons
before the final smoothing. Only the eventually periodic points need
the full smoothing estimate, and they have zero Bowen entropy.

## 1. Entropy conventions and the lower bound

Fix any auxiliary compatible metric \(d\) and let
\(d^{(n)}(x,y)=\max_{0\le j<n}d(T^jx,T^jy)\). For nonempty \(E\), use
the infimum of \(s\ge0\) such that for every \(\epsilon>0\) and every
minimum length \(m\) there are countable open covers of \(E\) by \(U\)
labelled with lengths \(n_U\ge m\), of \(d^{(n_U)}\)-diameter
less than \(\epsilon\), with arbitrarily small
\(\sum_U e^{-s n_U}\). This agrees with the Bowen-ball definition by
changing \(\epsilon\) by a constant factor. Uniform continuity gives
metric independence. Distributing an arbitrarily small cost over
countably many covers proves countable stability. Compact sets permit
finite subcovers. To see \(h_B(X)=h_{\rm top}(T)\) directly, ordinary
fixed-length covers give one inequality. For the other, take such a
finite variable-length open cover with total cost \(c<1\), maximal
length \(M\), and concatenate its members along successive orbit
segments until the first time their lengths total at least \(N\).
Each resulting intersection has \(d^{(N)}\)-diameter less than
\(\epsilon\), each word has weight at least \(e^{-s(N+M)}\), and the
sum of word weights is at most \(\sum_{j\ge1}c^j\). This bounds the
fixed-length entropy at scale \(\epsilon\) by \(s\).

Suppose \(\rho\) is admissible and \(b=\dim_H(X,\rho)<\infty\).
For any nonempty subset \(E\),
\[
                      h_B(E)\le a\dim_H(E,\rho).
 \tag{C4}
\]
Indeed open sets of sufficiently small positive diameter \(r\) in
\(\rho\) have orbit diameter below \(\epsilon\) for
\(n=\lfloor a^{-1}\log(\epsilon/r)\rfloor\) ticks. Their entropy
weights at exponent \(s\) are at most
\(e^s\epsilon^{-s/a}r^{s/a}\). Singleton open sets may be given
arbitrarily large lengths. Open covers suffice for Hausdorff dimension
by summably small enlargements.

Within any ball of perturbations in (C1), choose a tuple of
\(\rho\)-Lipschitz functions in its interior, using uniform Lipschitz
approximation on a compact metric space. The resulting map
\(F:x\mapsto(g_i(T^{t_i}x))_{i=1}^k\) to \(\mathbb R^k\) is Lipschitz.
If \(k>b\), a small constant shift avoids its image. If \(1\le k\le b\),
almost every constant shift \(z\) has
\(\dim_H F^{-1}(z)\le b-k\) whenever this fiber is nonempty. For
completeness, take \(p>b\) and successive finite closed covers of
vanishing mesh with summable total \(p\)-cost, obtained by taking
closures of finite open covers. Integrating the sum of
\((\operatorname{diam} U)^{p-k}\) over members with \(z\in F(U)\)
costs at most a constant times the \(p\)-cost. Thus for almost every
\(z\) these fiber costs tend to zero. Send \(p\downarrow b\) along a
sequence. By (C4) an arbitrarily small shift still in the perturbation
ball therefore gives \(H_k\le a(b-k)\) after taking the supremum.
The case \(k=0\) is (C4) itself. This proves the lower bound, including
both infinite cases.

## 2. A residual form of the entropy conditions

Assume henceforth \(D,H_0<\infty\). For each finite tuple
\(g=(g_1,\ldots,g_q)\) consider contacts
\[
                    g_i(T^t x)=\theta,\qquad \theta\in\mathbb Q.
\]
For a prescribed list \(A\) of \(k\) such equations let \(Z_A^*(g)\)
be its solution set restricted to points where the pairs
\((T^t x,i)\) listed are distinct. Then for a residual set of tuples
\[
                  h_B(Z_A^*(g))\le H_k\quad\text{for every } A.
 \tag{C5}
\]
In particular no orbit has more than \(D\) distinct point-index
contacts. Here and below the bound at \(-\infty\) means emptiness.

For independent components first work without the distinctness
restriction. For each rational \(s>H_k\), \(s>0\), and integers
\(l,m,j\ge1\), require a finite open cover of the compact zero set
at orbit diameter \(<1/l\), lengths \(\ge m\), total \(s\)-cost
\(<1/j\). This condition is open since the complement of its union
is compact with no common zero. It is dense by (C1), choosing a
perturbation with entropy strictly below \(s\). When \(H_k=-\infty\)
require simply the open dense condition of emptiness.

For reused components, restrict first to the compact set where all
sampled states for any one component are separated by at least \(1/r\)
in \(d\). Cover this set by finitely many compact patches where the
time images for each reused component are pairwise disjoint. This is
possible by taking sufficiently small neighborhoods, using continuity
and compactness. On one patch the same open requirements on its
restricted zero set are dense. Indeed perturb the separate functions
\(g_i-\theta\) independently as above, then on the disjoint images
prescribe their changes to the corresponding \(g_i\), extending each
change by Tietze with its norm bound. Intersect these open dense
conditions over all patches, \(r\), requirements and lists \(A\).
Countable stability proves (C5).

We may choose \(g\) so that a residual set of later auxiliary tuples
\(z\) make \((g,z)\) satisfy (C5) and themselves admit a residual set
of last tests \(u\) with \((g,z,u)\) satisfying (C5). For a dense open
condition in a product, project its intersection with each basic open
cylinder of the second factor onto the first. These projections are
open dense. Apply the resulting residual-section argument twice.

## 3. Counting comparisons on one Bowen set

Here are the estimates needed from [the comparison
filter](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/light.md) and [delayed
smoothing](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-light.md), including the
dependence of the horizons. Fix finitely many continuous observables
\(F_l:X\to[0,1]\), a uniform approximation tolerance \(\tau>0\),
and \(\eta>0\). Approximate each \(F_l\) by the mean of comparisons
against a fine grid of midpoint levels. Use one coordinate \(g_i\)
for each comparison, close to \(F_l\) minus its midpoint and chosen as
in §2. Fix a small positive rational \(c\). The grid mesh, perturbation
and \(c\) can be made so small that replacing the comparisons by any
numbers in \([0,1]\) forced to zero at \(g_i\le-2c\) and to one at
\(g_i\ge c\) gives error \(<\tau\) after averaging. Only midpoints in
an interval of length at most \(3c\) plus twice the perturbation need
be in doubt, in addition to the grid error.

Choose a fixed bound \(R=(D+2)^3\) on the number of names for each
of two arrays of bits. A name means a function of at most \(D\) real
parameters with Lipschitz bound depending only on \(D\), including
the constants zero and one. Choose \(m\) so that \(D\log R/m<\eta/2\)
and put \(P=m!\). With \(q\) the number of comparisons, choose \(L\)
so large that \(2qR\log(L+1)/L<\eta/2\), and \(J=(L-1)P\).
Use two smoothed bits \(A_i,B_i\) agreeing with the threshold signs
of \(g_i\) at levels \(-c,0\), respectively, whenever the distance to
that level is at least \(\sigma\), with \(0<\sigma<c/4\) to be fixed.
Write \(A_{i,t}=A_i(T^t x)\) and similarly for \(B\). The comparison is
\[
       C_{i,t}=\min(A_{i,t},Q_{i,t}),\qquad
       Q_{i,t}=\max_{0\le j<L} B_{i,t+jP}.
 \tag{C6}
\]
The required comparisons at \(g_i\le-2c\) and \(g_i\ge c\) follow
from the first bit and the inclusion of \(j=0\).

There is \(0<\zeta<c/4\) such that at most \(D\) pairs \((i,t)\)
in any block of \(m\) consecutive ticks can satisfy
\[
  |g_i(T^t x)+c|\le\zeta,\qquad
  \max_{0\le j<L}g_i(T^{t+jP}x)\ge-c/3.
 \tag{C7}
\]
Otherwise, by considering starting points at the beginning of the
block and using compactness, \(D+1\) exact hits at \(-c\) would
satisfy the second condition. By (C5) two must share a state and
index, so the state is periodic with period dividing \(P\). Every
tested future value there is \(-c\), a contradiction.

Choose \(\epsilon_0>0\) so all \(g_i\) oscillate by \(<\zeta/4\)
at \(d\)-distances below \(\epsilon_0\). Take \(\sigma<\zeta/4\).
Consider any set of \(d^{(n)}\)-diameter \(<\epsilon_0\), with bits
through time \(n+J-1\) given by the bounded lists of names above.
The same estimates apply to substituted bit arrays if they retain
the forced signs. After specifying the finite name lists and their
weak orders, the number of templates for the outputs through
time \(n-1\) is at most
\[
                              C_0 e^{\eta n}.                     \tag{C8}
\]
Here \(C_0\) may depend on the stage but is independent of \(n\),
\(\sigma\) and the number of sets. In applying this estimate we use
only a bounded number of choices for the lists, absorbed in \(C_0\).

Indeed, along each residue modulo \(P\), the positions where \(Q_i\)
is at least a given name form a union of intervals of length \(L\)
restricted to the output range. On a block of \(L\) indices the
complement is an interval, possibly empty. Across all levels and
residues there are at most \((L+1)^{2qR(n/L+2P)}\) possibilities.
For a fixed \(Q\) pattern, the first bit matters only at positions
where \(Q>0\), determined by the order including zero. Every such
position with more than one possible first-bit answer has
\(|g_i+c|\le\zeta\) for all candidates by the oscillation bound and
sign agreement. The second inequality of (C7) holds at these positions
for every candidate by \(Q>0\). Thus at most \(D\lceil n/m\rceil\)
positions still need a first-bit name, giving (C8). The cover needs
no oscillation estimate after time \(n-1\). Minima, maxima and
averages preserve the uniform Lipschitz bound within each template.

## 4. Choosing all lengths before smoothing

Fix an arbitrary integer \(n_0\ge1\) and cost budget \(\gamma>0\).
For a point whose forward orbit is **not** eventually periodic,
all its sampled states are distinct in time. Its entire list
\[
 \mathcal A(x)=\{(t,i,\theta): t\ge0,\ \theta\in\{-c,0\},\
                                  g_i(T^t x)=\theta\}
\]
therefore has size at most \(D\). There are countably many possible
lists. For each list \(A\) of size \(k\) the corresponding points
belong to \(Z_A^*(g)\) and have Bowen entropy at most \(H_k\) by
(C5). Include the empty list with \(k=0\). Choose countable open
covers of these sets by \(U\) of lengths \(n=n_U\ge n_0\) and
\(d^{(n)}\)-diameter \(<\epsilon_0\), assigning charge \(k_U=k\)
to each member. Intersect each \(U\) with the open condition
\[
             g_i(T^t x)\ne\theta
 \quad(0\le t<n_U+J,\ \theta\in\{-c,0\},\ (t,i,\theta)\notin A).
 \tag{C9}
\]
No point of that list originally covered is lost.

The eventually periodic set is a countable union of compact
\(\{x:T^{l+p}x=T^l x\}\), \(l\ge0,\ p\ge1\). On each compactum the
first \(l+p\) ticks control every length, so each has Bowen entropy
zero when nonempty. Cover this union with the same open diameter
and minimum length requirements and charge \(D\), omitting (C9).
Call those members exceptional. Since \(H_D\ge0\), the choices can
be made with
\[
        \sum_U \exp[-(H_{k_U}+\eta)n_U]<\gamma.                    \tag{C10}
\]
Simply distribute the budget over the countably many lists and the
exceptional set.

These open sets cover all of \(X\). Pass to a finite subcover and
shrink to compact subsets still covering \(X\), preserving all labels
and bounds. Write \(N=\max n_U\), \(K=N+J\). Only now choose
\(0<\sigma<\zeta/4\), smaller than every positive minimum of the
absolute differences in (C9) on their corresponding compact members.
There are finitely many such tests and each minimum is strictly
positive. **Every** admissible smoothing at tolerance \(\sigma\)
has at most \(k_U\) potentially fractional raw entries up to time
\(n_U+J-1\) on an ordinary member. They can be used directly as
parameters in \([0,1]\), with no substitution or approximation.
Their names are the coordinate projections and zero and one.
This applies also to any eventually periodic points incidentally
contained there.

## 5. Exceptional members with the same continuous comparisons

We give the smoothing step explicitly to ensure that the dependence
on the largest length causes no loss on the shorter members. Fix
\(b>0\), \(\xi=e^{-bN}\), and an integer \(M>4K/\xi\). Let
\(Y=\bigcup_{1\le p\le 2K}\operatorname{Fix}(T^p)\). On \(Y\)
the restriction of \(T\) is invertible since \(T^{(2K)!}\) is the
identity there. Extend \(g_i\circ(T|_Y)^{-M}\) continuously to \(X\)
and perturb the extensions by \(<\sigma/8\) to functions \(z_i\)
as in §2. When \(Y\) is empty start with arbitrary functions.
There is an open neighborhood \(V\) of \(Y\) with
\[
              |z_i(T^M x)-g_i(x)|<\sigma/4\qquad(x\in V).
\]
Take a jointly good final test \(u\) with \(u>1\) on \(Y\) and
\(u<-1\) off \(V\). Choose \(D+1\) distinct increasing rational
numbers \(r_l\in(-\sigma/4,\sigma/4)\).

There is a sufficiently small \(0<\delta<\min(1/2,\sigma/4)\)
such that for every \(x\) the following three counts sum to at
most \(D\). In the first two counts \(\theta\) ranges over
\(\{-c,0\}\).

1. Count the indices \(l\) with some witness
   \(|z_i(T^j x)-\theta-r_l|\le\delta\) at \(0\le j<3M+K\).
2. Count the triples \((t,i,\theta)\) with \(0\le t<K\),
   \(|g_i(T^t x)-\theta|\le\delta\) and \(u(T^t x)\le1/2\).
3. Count \(0\le t<K\) with \(|u(T^t x)|\le\delta\).

Otherwise take \(D+1\) fixed items with fixed witnesses along a
subsequence as \(\delta\to0\), using finiteness of all horizons.
A limit point gives distinct contacts. Different \(l\)'s cannot
give the same level for a common index, even across the two level
clusters. A repeated state at different times in the second or
third count would belong to \(Y\), violating the condition on \(u\).
The three blocks use separate functions. This contradicts (C5).

Take a continuous bump \(0\le\chi\le1\) vanishing outside
\((-\delta,\delta)\), with \(\chi(0)=1\). Set
\[
 \begin{split}
 s_l(x)&=1-\max_{i,\theta,\,0\le j<2M}
                    \chi(z_i(T^j x)-\theta-r_l),\\
 v_l(x)&=s_l(x)/\textstyle\sum_\nu s_\nu(x),\qquad
 w_l(x)=M^{-1}\sum_{p=0}^{M-1}v_l(T^p x),\\
 I_{i,\theta}(x)&=\sum_l w_l(x)
                      1_{\{z_i(T^M x)>\theta+r_l\}}.
 \end{split}                                                       \tag{C11}
\]
At least one \(s_l=1\) by the first count. At equality in any indicator
its weight vanishes since time \(M\) belongs to every averaging window
\([p,p+2M)\). Thus the inner bits \(I\) are continuous. Their signs
are forced on \(V\) outside the \(\sigma\) tolerance. For a continuous
ramp \(R_\delta\) from zero to one across \([-\delta,\delta]\),
constant beyond the endpoints, put
\[
 G=R_\delta(u),\qquad
 B_{i,\theta}=G I_{i,\theta}+(1-G)R_\delta(g_i-\theta).
 \tag{C12}
\]
These are the bits \(A_i,B_i\) of §3 for \(\theta=-c,0\).
Whenever the inner bit contributes the point belongs to \(V\), so
the required agreements hold everywhere.

On exceptional members only, in the array for \(x\) replace every
\(w(T^t x)\), \(0\le t<K\), by \(w(x)\). The error in each bit is
at most \(2K/M<\xi\) by the moving average, and the forced signs
remain exact. All \(l\) outside the first count have
\(s_l(T^p x)=1\) for every \(0\le p<M\), hence equal \(w_l(x)\).
Only the counted weights are needed as real parameters. The other
weights are determined by subtracting their sum from one and dividing
by the number of uncounted indices. At least one is uncounted.
Since the \(r_l\) are ordered, the inner bits are prefix sums of
these weights, at most \(D+2\) names. Fractional outer and gate
entries that matter are paid for by the second and third counts.
Irrelevant outer entries may be set to zero. In all, at most \(D\)
real parameters suffice and the blends have at most \(R=(D+2)^3\)
names. Index subsets and list sizes have only boundedly many choices.
The names are Lipschitz in their parameters with bounds depending
only on \(D\), on the admissible parameter sets. It is enough to
cover those sets by a grid, without evaluating the formula at
inadmissible points.

By (C8), on every member \(U\) the output array of the approximated
observables through time \(n_U-1\) can now be covered, for every
\(\xi\le r\le1\), by at most
\[
             C_0 e^{\eta n_U}(2/r)^{k_U}
                 \quad\text{sets of diameter } C_D r              \tag{C13}
\]
in the maximum norm, with \(C_D\) depending only on \(D\).
The ordinary members use their raw parameters from §4. The
exceptional members use the frozen arrays with the error absorbed
in \(C_D r\). The constant \(C_0\) is available before (C10).
All these covers concern the same continuous observables obtained
by averaging (C6) with (C12), within \(\tau\) of the original ones.

## 6. One metric for all positive caps

Choose a sequence of disjoint closed pairs whose interior rectangles
cover the off-diagonal of \(X^2\), using a countable basis and shrinking.
At stage \(s\ge1\) introduce one new continuous coordinate in
\([0,1]\) equal to zero and one on the two sets of its pair. Apply
§§3–5 to all \(s\) current coordinates with
\[
  b=n_0=s,\qquad \eta=1/s,\qquad
  \gamma=2^{-s}/\max(1,C_0).
\]
The tolerance \(\tau_s\) is at most \(2^{-s-4}\) and at most
\(2^{-s} e^{-jN_j}\) for every earlier maximal length \(N_j\).
Use first weight \(w_1'=1\) and after stage \(s\) take
\(w_{s+1}'=e^{-s N_s}\), choosing each new minimum length also
larger than earlier maximal lengths. The limiting coordinates
\(F_l^\infty\) separate points by the summable perturbation bound.
Thus
\[
              d_0(x,y)=\sup_l w_l'
                   |F_l^\infty(x)-F_l^\infty(y)|
\]
is a compatible metric. The singleton case can be handled directly.

Fix any \(a>0\) and
\(p>\max_{0\le k\le D}(k+H_k/a)\). For all large \(s>a\) take
\(r_U=e^{-a n_U}\) at stage \(s\), so \(r_U\ge e^{-sN_s}\).
For \(d_a\) in (C3), the times \(t\ge n_U\) cost at most \(r_U\),
future coordinates are bounded by \(e^{-sN_s}\), and all subsequent
changes of the current coordinates total at most \(e^{-sN_s}\).
Consequently the covers (C13) pull back to covers of \(X\) of
diameters at most \(C_D' r_U\) with the same counts. Their
\(p\)-cost is bounded by
\[
 (C_D')^p 2^D C_0
    \sum_U \exp[-(a(p-k_U)-1/s)n_U]
 \ \le\ (C_D')^p 2^D\, 2^{-s}.                                    \tag{C14}
\]
Indeed \(a(p-k)>H_k+2/s\) for all \(0\le k\le D\) eventually, so
(C10) applies. The mesh tends to zero since \(n_U\ge s\). This
proves the upper bound simultaneously for every cap, completing
Theorem C. The use of variable lengths proves a Hausdorff dimension
bound and does not furnish the same box dimension bound.

## 7. Consequences and local tests

**Local injectivity removes all delays from (C1).** Suppose \(X\)
is a countable union of compact sets of injectivity for each iterate
of \(T\), allowing different covers for different iterates. This
includes local homeomorphisms. Then \(H_k\) equals the same
supremum with all times zero. In fact one can test the latter
upper bound locally on a countable compact cover.

To prove this, write \(H_k^0\) for the restriction to time zero.
For a time list intersect finitely many countable covers so that
on each compact patch \(K\) all required iterates are injective.
Given \(f_i\), approximate the tuple of functions \(f_i\circ T^{t_i}\)
on \(X\) by a time-zero perturbation with zero entropy bound
\(H_k^0+\epsilon\), or empty zero set if \(H_k^0=-\infty\).
Transport its changes on \(K\) by the homeomorphisms
\(T^{t_i}:K\to T^{t_i}K\) and extend the changes to all of \(X\)
by Tietze. As in §2, each finite cheap-cover requirement on \(K\)
is open dense in the original space of tuples. Intersect over
requirements and patches and use countable stability. This proves
\(H_k\le H_k^0\). The reverse is immediate. The same argument works
if the time-zero perturbations are constructed just on each patch
with the claimed entropy bound there, taking a common refinement
with the injectivity cover. All entropy computations on patches
still use the original forward dynamics.

**Attainment of entropy cost.** Suppose \(0<H_0<\infty\) and
\(D<\infty\). Write
\[
              a_*=\min_{1\le k\le D}(H_0-H_k)/k
\]
with empty minimum \(+\infty\). Then \(Q_T(a)=H_0\) precisely on
\(0<a\le a_*\). The infimum of
\(\dim_H(X,\rho)\log^+\operatorname{Lip}_\rho T\) over compatible
Lipschitz metrics is attained exactly when \(H_1<H_0\), including
\(H_1=-\infty\). Indeed the infimum follows by sending \(a\downarrow0\)
in (C2). Positive entropy forces an actual log Lipschitz constant
\(a>0\) by the entropy bound, so an attaining metric must be at
such a cap. Conversely the minimizer there attains, with the actual
log Lipschitz constant equal to the cap by the same bound. Thus
nonattainment at positive finite entropy is equivalent to robust
one-slot zero sets carrying arbitrarily close to the full entropy
when \(D\) is finite. This does not assert that a single witness
attains the supremum or that its zeros are invariant.

**Every finite nonincreasing spectrum occurs.** Given an integer
\(D\ge0\) and \(h_0\ge h_1\ge\cdots\ge h_D\ge0\) finite, there is a
compact metrizable system with \(H_i=h_i\) for \(0\le i\le D\)
and \(H_{D+1}=-\infty\). Thus (C2) gives exactly the possible finite
profiles, with unrestricted changes in the active integer slope
subject to this maximum formula.

For each \(i\) take a compact zero-dimensional system
\((Y_i,S_i)\) with entropy \(h_i\). An elementary choice uses a
sequence of positive integers \(m_l=\lfloor e^{l h_i}\rfloor\).
On component \(l\) cycle through \(l\) phases, advancing a one-sided
full \(m_l\)-shift once at wraparound. Its entropy is
\((\log m_l)/l\) by counting words. Add a single fixed point at
infinity to the disjoint union. The resulting space is compact
metrizable and zero-dimensional, the map continuous, and the entropy
is the supremum of the component entropies by countable stability
and §1.

Take the finite disjoint union of \(Y_i\times[0,1]^i\) with
\(S_i\times\mathrm{id}\). Each component has entropy \(h_i\),
since the cube costs a fixed covering number at each fixed
resolution. For \(k\ge1\), any time-zero map to \(\mathbb R^k\)
on a component with \(i<k\) can be perturbed to avoid zero. Approximate
by a map constant on the members of a finite clopen partition in
the first variable and piecewise affine on a fine triangulation in
the second, and translate off its finite union of lower-dimensional
image simplices. This argument works on every patch by extending
functions first. Each clock shift has a finite cover of injectivity
for any fixed iterate, using prefixes of the shift coordinates,
and adding the point at infinity costs one more patch in a countable
cover. Hence the preceding local test applies. Avoid all components
with \(i<k\), leaving entropy at most \(h_k\), or no points when
\(k>D\). In the other direction, on component \(k\) choose the
\(k\) cube coordinates minus \(1/2\), extended arbitrarily elsewhere.
Every sufficiently small perturbation has a common zero on each
cube by the multidimensional intermediate value theorem. The
projection of the zero set from that component covers \(Y_k\), so
its entropy is at least \(h_k\), since uniform continuity takes
Bowen covers to covers of small orbit diameter. More explicitly
one may enlarge each projected set to an open set of twice that
diameter tolerance. This proves the realization.

In particular the profile can lose information. For \(h>0\) the
spectra \((h,0,0)\) and \((h,h/2,0)\) both give
\(Q_T(a)=\max(h,2a)\). The full robust entropy sequence distinguishes
the examples. The profile records only the upper concave envelope
of those data.
