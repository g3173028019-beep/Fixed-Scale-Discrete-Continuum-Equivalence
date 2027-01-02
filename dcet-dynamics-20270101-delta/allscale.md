# An all-scale metric without a periodic-boundary hypothesis

Let \(T:X\to X\) be continuous on a nonempty compact metrizable
space. Write \(h=h_{\rm top}(T)\) and \(D=D_*(T)\) for the maximum
number of independently perturbed real time slots forcing a
simultaneous zero, as in [C](caps.md).

**Theorem A.** If \(D,h<\infty\), one compatible metric \(d_0\le1\)
gives, simultaneously at every \(a>0\),
\[
   d_a(x,y)=\sup_{t\ge0}e^{-at}d_0(T^t x,T^t y),\qquad
   \operatorname{Lip}_{d_a}T\le e^a,\qquad
   \boxed{\ \overline{\dim}_{B}(X,d_a)\le D+h/a.\ }               \tag{A1}
\]
There is no restriction on periodic sets. At zero entropy the value
\(D\) is the attained optimum for Hausdorff, packing, lower box and
upper box dimensions at every positive cap. At positive entropy this
upper bound is sharp even for homeomorphisms with Hausdorff optimum
\(\max(D,h/a)\), by [Theorem B](box.md). Thus for any prescribed
\(h,D\) the bound is the exact worst case.

The multilevel argument of [PB3](review-box.md) counts repeated
visits to a small transition interval once when the identical state
recurs. In general nearby distinct states can converge to one point
of a periodic orbit. Arbitrarily many independent binary choices
at those visits would cost too much. We use several shifted grids
and suppress every shift whose cuts are too close to **any**
input value on a short future block. There are enough shifts
because only a bounded number of fractional offsets occur on
the preceding grid. Sliding maxima make the suppression patterns
inexpensive. Only \(D\) shift indices can ever be fractional on
a new block, which closes the induction with a fixed number of
offsets.

## 1. A finite smoothing device

We use [the delayed comparison argument](caps.md) in its raw form,
before the comparison filter. Put \(R_0=(D+2)^3\).
For any finite list of real continuous tests \(f_b\), positive
tolerances \(\lambda,\xi\) and finite horizon \(K\), one can form
continuous bits \(U_b:X\to[0,1]\) agreeing with the binary sign
\(1_{\{f_b>0\}}\) whenever \(|f_b|\ge\lambda\). On each trajectory
through times \(0\le t<K\) one may substitute arrays
\(\widehat U_{b,t}\in[0,1]\) with these properties.

1. The substitution changes entries by at most \(\xi\), retaining
   every forced binary answer.
2. The entries of each substituted array, over all \(b,t\)
   together, come from at most \(R_0\) named values including
   zero and one. Those values are uniformly Lipschitz functions
   of at most \(D\) parameters in \([0,1]\) with bounds depending
   only on \(D\). The list of functions comes from a finite menu
   depending only on \(D\). The sequence of the names is allowed
   to be arbitrary for now.
3. Over this entire array at most \(D\) distinct indices \(b\)
   have even one possibly fractional answer. For the other indices
   every answer, both before and after substitution, is binary and
   identical in the two arrays.

Here the signs at levels inside the tolerance are free to change.
For precision choose \(g_b\) within \(\lambda/3\) of \(f_b\)
with the generic distinct-contact bound and the residual extension
property of [C, §2](caps.md). There exists
\(0<\sigma<\lambda/3\) so that for each \(x\) at most \(D\)
distinct indices \(b\) have a witness
\(|g_b(T^t x)|\le\sigma\) at some \(t<K\). Otherwise compactness
and passage to fixed witnesses give \(D+1\) distinct point-index
contacts. This step counts **indices**, without any assertion
about the number of occurrences of one index.

Apply [C, §5, equations (C11)–(C12)](caps.md) at just the one
level zero, with sign tolerance \(\sigma\), error \(\xi\), horizon
\(K\), and delay \(M>4K/\xi\). The moving-average vector is frozen
at time zero for the substitution. That proof gives the joint
parameter count using a look-ahead of \(3M+K\) for its auxiliary
tests, and retains the signs for \(|g_b|\ge\sigma\).
The menu consists of prefix sums of the weight vector with all
uncounted coordinates equal, fractional outer and gate coordinates
among the parameters, and the blends of these values. These are
finitely many formulas independent of the horizon and of the
number of tests. This proves all three assertions, including
the statement about actual bits in part 3.

## 2. Quantizing without recording unstable signs

Fix constants depending only on \(D\),
\[
   R=2+\sum_{p=0}^{D} R_0^p,\qquad q=R+R_0+1,\qquad
   \beta=\frac{1}{100(q+1)} .
\]
For \(j\ge1\) put
\[
 m_j=2^j,\quad m_0=1,\qquad M_j=2^{j^2},\qquad
 L_0=1,\quad L_j=\prod_{l=1}^j M_l,\quad r_j=L_j^{-1},
 \qquad \xi_j=\frac{\beta}{10q M_{j+1}}.                          \tag{A2}
\]
At stage \(j\) the output coordinates \(H_{i,j}:X\to[0,1]\),
\(1\le i\le j\), have this property on every block of \(m_j\)
consecutive times. There are \(R\) offsets in \([0,1]\) depending
on the block so that **every** sampled coordinate is within
\(\beta r_{j+1}/10\) of a number
\[
                   r_j(k+\theta),\quad k\in\mathbb Z,\quad
                   \theta\text{ one of those offsets}.            \tag{A3}
\]
Repeated offsets are harmless. This property will follow from a
stronger description giving the code length.

Take a countable sequence of pairs of disjoint compact sets whose
interior rectangles cover the off-diagonal, using a countable
basis. For a singleton the theorem is immediate. At stage \(j\)
let \(F_i=H_{i,j-1}\) for \(i<j\). For the new coordinate use
§1 with a single test equal to \(-1\) and \(1\) on the two sets
of the \(j\)-th pair, sign tolerance \(1/2\), error
\(\beta r_j/10\) and horizon \(m_{j-1}\). Its continuous bit
is \(F_j\), taking exact values zero and one on the designated
sets. On each block of \(m_{j-1}\) times its values lie within
\(\beta r_j/10\) of a list of \(R_0\) numbers.

For each shift index \(1\le b\le q\) form the cuts
\[
        \mathcal C_b=\{r_j(k+b/(q+1)):0\le k<L_j\}.
\]
Modulo \(r_j\) all shift positions have circular separation at
least \(100\beta r_j\). Since \(r_{j-1}/r_j=M_j\) is integral,
the previous offsets (A3) reduce modulo \(r_j\) to at most \(R\)
positions, apart from the stated error \(\beta r_j/10\).
Together with \(F_j\) this gives at most \(R+R_0\) approximate
residues for all input values on each block of \(m_{j-1}\) times.
The same holds at the initial stage with no old coordinates.
Thus some index \(b\) has every input on this whole block at
distance greater than \(5\beta r_j\) from \(\mathcal C_b\).

Apply §1 jointly with horizon \(K=m_j+m_{j-1}\), error \(\xi_j\),
sign tolerance \(\beta r_j\), and tests
\[
       f_b(x)=4\beta r_j-
             \min_{1\le i\le j}\operatorname{dist}(F_i(x),\mathcal C_b).
\]
Write the resulting continuous bits as \(U_b\) and put
\[
 B_b(x)=\max_{0\le t<m_{j-1}} U_b(T^t x),\qquad
 v_b(x)=(1-B_b(x))\prod_{l<b}B_l(x).                               \tag{A4}
\]
One \(B_b(x)\) is zero by the preceding residue count. Thus the
\(v_b\)'s sum to one. If any current coordinate is within
\(3\beta r_j\) of a cut of index \(b\), then \(B_b=1\), so
\(v_b=0\). Both statements hold also for the substituted arrays
on every output block, with sliding maxima of \(\widehat U\).

Define
\[
 Q_b(v)=r_j\#\{c\in\mathcal C_b:c<v\},\qquad
 H_{i,j}(x)=\sum_{b=1}^q v_b(x)Q_b(F_i(x)).                       \tag{A5}
\]
Every jump discontinuity of \(Q_b\) is removed by the vanishing
weight on a neighborhood of its cut. Thus the outputs are continuous.
They preserve zero and one and change every input by at most \(r_j\).

For \(v\in[0,1]\) write \(k=\min(L_j-1,\lfloor v/r_j\rfloor)\).
The values \(Q_b(v)/r_j\) equal \(k+1\) for an initial segment
\(1\le b\le l\) and \(k\) thereafter. The segment may be empty
or full. Thus the weighted average is exactly
\[
                r_j\left(k+1-\prod_{b=1}^l B_b\right).            \tag{A6}
\]
Use a substituted array of §1 on the extended block of length
\(K\) and denote the corresponding sliding maxima by
\(\widehat B_{b,t}\). Throughout the output block of length \(m_j\)
formula (A6) changes by at most \(q\xi_j r_j=\beta r_{j+1}/10\),
since each maximum changes by at most \(\xi_j\).
The substituted maxima take their values from the \(R_0\) names.
For all but at most \(D\) indices \(b\) they are binary throughout
the block. Hence every product in (A6) is zero, one or a product
of at most \(D\) of those names. This proves (A3) for all coordinates
at once, with the same \(R\) at every stage.

## 3. How many refinements are needed on each block?

Suppose approximate inputs are already known on a block, for any
subset of the coordinates, to accuracy \(\beta r_j\) in the
maximum norm. Clip these approximations to \([0,1]\).
For the specified coordinates one can encode the corresponding
outputs to accuracy \(\beta r_{j+1}\) using at most
\[
                 C_D (m_j+1)^{C_D} M_{j+1}^{D}                   \tag{A7}
\]
choices per block of \(m_j\) times. The estimate also holds if
only an initial portion of the block is needed. No accuracy
assumption is needed on the other coordinates.

First record the list of formulas in §1 and the weak order of the
names including zero and one, at bounded cost. For a fixed \(b\)
and a fixed name, the upper level set of the sliding maximum
\(\widehat B_{b,t}\) is a union of intervals of \(m_{j-1}\)
consecutive positions restricted to the output range. Within
any block of that length its complement is an interval, possibly
empty. It therefore takes at most \((m_{j-1}+1)^2\) choices to
record the level set on such a block. The output block is exactly
two such blocks. Over \(qR_0\) tests this is a polynomial in
\(m_j+1\) of degree depending only on \(D\), and determines a
name at every needed position of every maximum, allowing a fixed
tie-breaking convention. No sequence of raw sign choices is
recorded.

Next encode the at most \(D\) real parameters of the substituted
list by a grid fine enough to approximate each of the named values
to accuracy \(\xi_j\). This costs at most
\(C_D M_{j+1}^{D}\) by their uniform Lipschitz bound and (A2).
Representatives may be selected in the admissible parameter
sets with the specified weak order.

To decode, temporarily use the exact substituted maxima and weights.
Computing (A5) with the approximate inputs in place of the actual
ones gives exactly the same result for these weights. Indeed any
changed comparison must be within \(\beta r_j\) of its cut on
the actual input. Its weight vanishes by (A4), including after
substitution. Now apply (A6) with the approximate input's integer
and prefix and the recorded approximate values for the maxima.
This adds at most \(q\xi_j r_j\) to the previous substitution
error. The result is within \(\beta r_{j+1}\) of the true output.
In particular, errors do not accumulate from earlier stages.
Even when the requested portion of a block ends early, the
sliding maxima can be encoded on the full block of the actual
orbit and used just on that portion. This proves (A7).

## 4. Summing all levels

The coordinates \(H_{i,j}\) converge uniformly for fixed \(i\)
to continuous \(H_i\), by the summable changes. The original
opposite face values of each introduced coordinate persist, so
these functions separate points. For a fixed \(s\) choose
\(N_s\) so large that all arrays of the \(s\) coordinates
\(H_{i,s}\) through length \(n\) admit approximations to
\(\beta r_{s+1}\) using at most \(e^{(h+1/s)n}\) choices
for every \(n\ge N_s\). This is the fixed-scale entropy bound
applied to a finite open cover on which all these observables
have small oscillation. Choose strictly increasing \(B_s\) with
\(B_s\ge sN_s+\log L_s+s\), and put
\[
              d_0(x,y)=\sup_{i\ge1}e^{-B_i}|H_i(x)-H_i(y)|.
\]
This is compatible by separation, compactness and uniform tail
decay. Larger choices of the \(B_s\) work as well.

At resolution \(e^{-R'}\), set \(s=\max\{i:B_i\le R'\}\)
and let \(J\) be least with \(\log L_J\ge R'\).
For large \(R'\) both indices tend to infinity and \(s\le J\).
Take \(n=\lceil R'/a\rceil\). Eventually \(n\ge N_s\).
Encode the initial \(s\) coordinates at level \(s\) as above,
then use (A7) for \(j=s+1,\ldots,J\), retaining only these same
coordinates. The later ones influence the maxima but need no
labels of their own. The additional logarithmic count is bounded by
\[
 \begin{split}
 &\sum_{j=s+1}^J \lceil n/2^j\rceil
                     \bigl(D\log M_{j+1}+O_D(j+1)\bigr)\\
 &\qquad\le O_D(n)\sum_{j>s}2^{-j}(j+1)^2
                +D\log L_{J+1}+O_D(J^2)
          \ \le\ D R'+o(R').                                     \tag{A8}
 \end{split}
\]
Here \(\log L_J=(\log2)\sum_{i\le J}i^2\), so
\(J=O((R')^{1/3})\) and the overshoot through level \(J+1\)
is \(O(J^2)\). In particular even the last partially used block
at each level fits the bound. The same estimate holds uniformly
for \(n\le C R'\) with any fixed \(C\), provided the starting
level code is available.

At the final level the approximation errors and all subsequent
coordinate changes are \(O(r_{J+1})\), hence \(O(e^{-R'})\).
Omitted coordinates and times beyond the horizon have discounted
weights at most \(e^{-R'}\). Each complete code gives a set of
\(d_a\)-diameter \(O(e^{-R'})\), so the logarithm of the covering
count is at most \((h/a+D)R'+o(R')\). This holds at **every**
large \(R'\), proving (A1). The zero-entropy lower bound follows
from the robust-meeting obstruction for Hausdorff dimension in
[C, §1](caps.md).

## 5. Arbitrary positive local budgets, including every iterate

The same \(d_0\), with larger \(B_s\) if necessary, also yields a
sharp universal comparison for [the local iterate
problem](review-pressure.md). For each \(j\ge1\) let
\(v_j:X\to(0,\infty)\) be continuous and prescribe local pairwise
log Lipschitz bounds \(v_j\) for \(T^j\), as in (R3). Allow a
finite prefix or the entire infinite sequence. Write
\[
                 b_*=\sup_K b_{W^K}(X)
\]
over the permitted prefixes, using the minimum path costs (R4).
For a finite list the supremum is its last term. For one weight
\(u=v_1\), this is exactly
\(\sup_{\mu\in\mathcal M_T}h_\mu(T)/\int u\,d\mu\) by (P6).

**Theorem AW.** A compatible metric satisfying all these bounds
can be chosen with
\[
                  \overline{\dim}_B(X,\rho)\le D+b_* .             \tag{A9}
\]
If \(b_*=\infty\) every admissible metric has infinite Hausdorff
dimension. Otherwise the bound is within \(D\) of the lower
bound on Hausdorff dimension. The additive \(D\) cannot be
improved uniformly by (B1) with a constant one-step budget.
The initial metric \(d_0\) can be chosen for all lists at once.
For one weight the chain construction (P4) works directly.

### Fixed resolution from finite-prefix covers

Fix a finite tuple. Suppress \(K\) and retain \(m,M,C=KM\) of
[§4 of the iterate theorem](review-pressure.md). In addition to
(R6) we have
\[
 W_{n+t}(x)\ge W_n(x)+W_t(T^n x)-C.
\]
If an optimal path crosses time \(n\) inside a jump, replace that
one jump by unit jumps at cost at most \(C\) more. The resulting
path breaks at \(n\), proving the inequality.

For any \(\lambda>b_W(X)\) and any small fixed orbit-diameter
requirement, choose a finite variable-length open cover by members
\(V\) of lengths \(n_V\) satisfying
\[
      w_V=\inf_V W_{n_V}-C\ \ge\ m n_V/2>0,\qquad
             \sum_V e^{-\lambda w_V}<1/2 .                        \tag{A10}
\]
Long enough lengths and a sufficiently small budget in the
definition of \(b_W\) suffice, by compactness. Let \(w_{\max}\)
be the largest \(w_V\). For scale \(e^{-R'}\), concatenate
members along trajectories until their accumulated \(w_V\)
first reaches \(R'+C\). Each nonempty intersection has the
required orbit diameter through its total length \(n\), and
\[
 \inf W_n\ge R'+C,\quad
 n\le 2(R'+C+w_{\max})/m,\quad
 \#\{\text{words}\}\le e^{\lambda(R'+C+w_{\max})}.                \tag{A11}
\]
Indeed the almost-additive inequality subtracts at most \(C\)
per concatenation, already paid in each weight. The sum of
all word weights is at most \(\sum_{l\ge1}2^{-l}\), and no
stopping word has cost smaller than the reciprocal of the
displayed count bound. For all \(t\ge n\), (R6) gives
\(W_t\ge R'\) on that intersection.

### A diagonal choice valid at all resolutions

Enumerate a countable dense collection of finite positive tuples
of each length in one list. For tuple \(i\) write \(m_i,C_i,W^i\)
for its data. Choose increasing initial portions of this list,
of sizes \(l_s\to\infty\) sufficiently slowly that
\[
 \max_{i\le l_s}\frac1{m_i}
       \sum_{j>s}2^{-j}(j+1)^2\longrightarrow0 .
\]
At level \(s\), for every \(i\le l_s\) take (A10) with
\(\lambda_{s,i}=b_{W^i}(X)+1/s\), requiring orbit diameter
small enough that the \(s\) observables \(H_{p,s}\) have
oscillation at most \(\beta r_{s+1}\) at every tick.
Increase \(B_s\) in §4 to ensure
\[
   (1+\lambda_{s,i})(C_i+w_{\max,s,i})\le B_s/s
                               \qquad(i\le l_s).                 \tag{A12}
\]
These are finite requirements on the initial weights. They do
not change any of the actual observables or the refinement codes.

Given a true infinite sequence, select for each sufficiently large
\(s\) a tuple \(i=i(s)\le l_s\) of length \(K_s\to\infty\)
approximating the corresponding true prefix from below with
relative error \(\epsilon_s\to0\). For instance, take the largest
\(k\le s\) for which the list so far contains a length-\(k\)
approximation from below within \(1/(k+1)\) in relative error.
Each fixed \(k\) eventually qualifies. For a finite true list
use its full length and improve the relative error as the
available collection grows. Then
\[
                 b_{W^i}(X)\le b_* /(1-\epsilon_s).
\]
Only \(b_*<\infty\) needs consideration for the upper estimate.

Use (R7) with the true penalties and initial metric \(d_0\).
In the infinite case choose \(\delta_j\le1/j\) positive, so
\(\delta_j\le e^{-B_{s+1}}\) whenever \(j>K_s\) at a selected
stage. There are finitely many such requirements for each fixed
\(j\). In the finite case restrict the words to that list and
use no truncations. For a single one-step penalty one may instead
use (P4), with the same estimates below.

For \(B_s\le R'<B_{s+1}\), start with the cover (A11) corresponding
to \(i(s)\). Its logarithmic count is at most
\((b_*+o(1))R'\) by (A12). On each member, record the initial
\(s\) coordinate arrays by a representative. Now use (A7)
through level \(J\) of §4. Although the lengths \(n\) may vary,
on every member we have \(n\le4R'/m_i\) for large \(s\).
The choice of \(l_s\) therefore gives the same additional
\(D R'+o(R')\) bound in (A8) uniformly. The resulting pieces
have \(d_0\)-diameter \(O(e^{-R'})\) along the first \(n\)
iterates. Words in (R7) containing a jump \(>K_s\) contribute
at most \(e^{-R'}\). Words using the finite prefix and of total
length \(t\ge n\) contribute at most \(e^{-W^i_t}\le e^{-R'}\)
by (A11), since the approximating costs are lower bounds.
For (P4) the same bound holds separately at both endpoints.
All shorter words are controlled by the array diameters.
The chain metric is no larger than the edge cost, and satisfies
the prescribed local inequalities by the proof of Theorem I.
This proves (A9) at every resolution. The lower bound \(b_*\)
itself follows from the \(k=0\) terms in (R5).

## 6. Restricting to countably many arbitrary compact sets

For nonempty compact \(E\subset X\) let \(D(E)\) be the largest
size of a list as in (C1) forcing a meeting **with starting point
in \(E\)**. No invariance of \(E\) is assumed. Let \(h_U(E)\)
be upper capacity entropy, the limit as \(\epsilon\downarrow0\)
of the upper exponential growth rates of minimal covering counts
at orbit diameter \(\epsilon\) and length \(n\).

**Theorem AR.** For any countable family of nonempty compact
subsets \(E_i\subset X\), one can choose the metric of Theorem A
so that simultaneously for all \(i\) and \(a>0\),
\[
 \max\{D(E_i),h_U(E_i)/a\}
   \le \overline{\dim}_B(E_i,d_a)
   \le D(E_i)+h_U(E_i)/a .                                        \tag{A13}
\]
The lower bound holds for every compatible metric at cap \(e^a\).
For a homeomorphism \(D(E_i)=\dim_{\rm top}E_i\).

For the lower bounds, a set of diameter \(\epsilon e^{-an}\)
has orbit diameter at most \(\epsilon\) for \(n\) ticks. Also
\(\dim_H(E_i,\rho)\ge D(E_i)\) for every admissible metric:
approximate the witnessing functions by Lipschitz ones and shift
their sampled vector by an arbitrarily small constant outside
its image on \(E_i\) if that image has dimension below the number
of slots. For a homeomorphism one may pull each observation back
by its iterate independently. At time zero the maximal stable
number is covering dimension by the usual characterization by
avoidance of the origin, extending changes from \(E_i\) to \(X\)
by Tietze.

Here is the modification for the upper bound. The generic
distinct-contact bound can be required simultaneously on every
\(E_i\) with its own \(D(E_i)\). In the compact patch proof
of [C, §2](caps.md) intersect the distinctness loci with \(E_i\).
For \(D(E_i)+1\) independent observations, avoidance on \(E_i\)
is open dense by the definition. The same disjoint-image extension
on each patch and countable intersections give the result, with
the residual sections needed for the delayed tests.

At stage \(j\) require the finite smoothing device to give at most
\(D(E_i)\) parameters on blocks **starting** in \(E_i\) for every
\(i\le j\). The compactness argument choosing the final width in
(C11)–(C12) applies on each of these finitely many compact sets,
using its own contact count. In detail, if more than \(D(E_i)\)
items in the three counts persisted at arbitrarily small widths,
the finite auxiliary horizon would give a limit in \(E_i\) and
fixed witnesses. The same exclusion of short periodic repeats
outside the inner gate gives distinct point-index contacts there.
Thus take a common smaller width. Keep \(D+1\) auxiliary shifts
as before. With only \(k\) counted shifts their weights require
only \(k\) real parameters, since the \(D+1-k\) remaining weights
are all equal. Hence (A7) for the first block starting in \(E_i\)
has exponent \(D(E_i)\) on \(M_{j+1}\), and the uniform polynomial
and offset bounds are unchanged.

Choose \(N_s\) in §4 sufficiently large also for the coarse
array codes on \(E_i,\ i\le s\), at their respective rates
\(h_U(E_i)+1/s\). A finite open cover of sufficiently small
diameter in the orbit metric gives these codes by uniform
continuity. Fix \(i,a\) and let the resolution tend to zero,
so eventually \(s\ge i\). For \(2^j<n\) use the unreduced
block costs. Their total from \(s+1\) onward is at most
\[
        O_D(n)\sum_{j>s}2^{-j}(j+1)^2+O_D((1+\log n)^3)=o(n).
\]
For \(2^j\ge n\) there is just one partially used block, beginning
in \(E_i\). All these terms together are bounded by
\(D(E_i)\log L_{J+1}+O_D(J^2)\). This proves (A13). The
restriction on starting points explains why no control of
\(D(\overline{\bigcup_{t\ge0}T^tE_i})\) is needed.

**Packing consequence.** By countable stability of packing
dimension and its upper box bound,
\[
 Q_P(a)\ \le\
 \inf_{\substack{X=\bigcup_i E_i\\ E_i\ {\rm compact}}}
           \ \sup_i\{aD(E_i)+h_U(E_i)\}.                           \tag{A14}
\]
Here the infimum runs over countable covers by nonempty compact
pieces. In particular if such a cover exists with every member
satisfying \(D(E_i)=0\) or \(h_U(E_i)=0\), then
\[
                Q_P(a)=Q_H(a)=\max(aD,h)
\]
at every cap, by (A13) and the universal Hausdorff lower bound.
One metric family attains both. This condition allows the
maximal box gap (B1), where the base is zero-dimensional and
each of the countably many individual cubes has zero upper
capacity entropy. In general (A14) is only an upper bound. A
piece may use the same directions to generate entropy and to
force meetings.
