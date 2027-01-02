# Recovering the process from an unmarked tree with commensurate lengths

A typical exact fiber can identify the weak cosine sign process
**even with a single unknown step length and no posterior**. The
observable is the rate of a repeated split pattern along paths
of maximal dimension. The gap in the pattern can be chosen from
the observed dimension alone once the length unit has been recovered.
At that gap a split forces a block consisting of one sign followed
by many copies of its opposite. There is no need to know the
orientation of any individual branch.

Section 1 proves the one-step result. Sections 2–3 recover rationally
related lengths in the two conventions of [variational](variational.md),
including the unknown convention itself when the speeds differ.
Section 4 specifies the dependence on denominator size and gives
examples with equal dimensions distinguished by the new statistic.

Work with the normalized charts \(T_q\) of
[January](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). Put
\[
 e=\epsilon^2>0,\qquad r=1/2+e/2+\rho e^2,\quad |\rho|\le1,
 \qquad P_0=P_{\rm top}(\phi).
\]
Here \(r\) is the heat multiplier and \(\phi\) the log first width.
Use \(o(1)\) uniformly in the specified window as \(e\downarrow0\).
The result concerns sufficiently weak fixed positive strengths.

## 1. The equal-length theorem

Assume first \(h_\nu>\chi_\nu\) for the actual sign process.
In fact the proof applies whenever \(A=2\rho-1/30\ge 1/10\).
Let \(q\) be any finite or infinite chart. Give the observer just
\(T_q^{-1}(y)\) as a compact metric space with distance
\[
        d(z,z')=C\exp(-a|z\wedge z'|),\qquad C,a>0              \tag{C1}
\]
and **no** word labels, ordering of children, preferred code,
measure, length unit, chart or reading. For length-almost every
\(y\) in its support, this determines \(a,r,e\) and hence the
entire stationary sign law. In the strict entropy-excess regime
this includes almost every sampled reading by [FC9](fixed-chart.md).
An extension to vanishing local log errors is given below.

### 1.1. Scales at a split

Write \(c_{p,\pm}\) for the two child widths in a normalized
chart \(p\). Their overlap length is \(g_p=c_{p,+}+c_{p,-}-1\).
By [the transition expansion (T2)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md)
and [the pressure expansion](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md),
uniformly in every finite or infinite chart,
\[
     P_0=e^2(A+O(e)),\qquad
     g_p=e^2(A-C S(p)+O(e)),\qquad
     c_{p,\pm}=1/2+O(e),
\]
where \(C=(1-2/512)/(4\cdot15\cdot511)\) and
\(|S(p)|\le256/1785\). In particular
\[
                0.999 P_0<g_p<1.001 P_0                       \tag{C2}
\]
throughout the indicated range after reducing the window.
This includes the strict entropy-excess range since
\(P_0=h_\nu-\chi_\nu+(3-1/5+1/252)e^2/2+O(e^3)\) by the
pressure Taylor expansion at \(\psi\). All cylinders have interval
images since both child hulls cover each parent and widths shrink
uniformly.

For a true code \(z\) and initial chart \(q\) call depth \(i\)
a split if both next symbols occur among codes on the same fiber
with prefix \(Z_i=z|_i\). Write \(p_i=\overline{Z_i}q\) for the
residual chart. The test is exactly
\[
       D_i=1_{\{T_{p_i}(\sigma^i z)\in[1-c_{p_i,+},c_{p_i,-}]\}} .
\]
In particular a splitting reading in normalized coordinates
is \(1/2+O(e)\).

Choose the integer \(k\) by
\[
                   1.2\le 2^{k+1}P_0<2.4 .                    \tag{C3}
\]
Thus \(k\to\infty,\ ek\to0\) in the weak window. Put
\(w_s=s(-s)^{k-1}\) for signs \(s=\pm\).

**Short-gap identity.** Conditional on \(D_{i+k}=1\),
\[
           D_i=1\quad\Longleftrightarrow\quad
                            z_i\cdots z_{i+k-1}\in\{w_+,w_-\}.
                                                               \tag{C4}
\]
There can be no split strictly between these two on that path
if both occur. Indeed (C4) uses only the two split tests, without
assuming consecutiveness.

For its proof suppose the first sign is plus. The reading's distance
from the left edge of the plus child must be at most \(g_p\).
Measured in units \(2^{-k-1}\), this distance for a length-\(k\)
word with terminal split is within relative \(o(1)\) of
\[
               1+\sum_{\substack{1\le j<k\\z_{i+j}=+}}2^{k-j}.
\]
This follows by adding the left offsets \(1-c_{p',+}\) times
the preceding width product, plus the terminal reading times the
full width. Each product of at most \(k\) widths is within relative
\(O(ek)\) of its dyadic value, uniformly even along mixed histories.
All summands are nonnegative. For initial minus use the distance
from the right edge of the minus child and the opposite digits.
The displayed number is 1 or at least 3. By (C2)–(C3) the threshold
is strictly between those values with a fixed margin. The same
calculation for depths up to \(k-2\) gives a minimum distance in
these units at least \(4-o(1)\), so two splits have separation
at least \(k-1\). This also proves the consecutiveness assertion.

### 1.2. The stationary split frequencies are intrinsic

A closed positive-diameter ball in (C1) is the set under a split
prefix and conversely, with diameter \(C e^{-ai}\) at depth \(i\).
Repeated unary levels give no extra sets. Thus for a point of the
unmarked tree its split depths, up to translation and the unit \(a\),
are visible by taking minus the log diameters of the distinct balls
through it.

Let \(\mu\) be the equilibrium law of \(\phi\), and use its
two-sided extension when interpreting tests \(D_i\) in stationarity.

For every finite set of offsets \(I\subset\mathbb Z_{\ge0}\) put
\[
                      d_I=\Pr_{\widehat\mu}
                           \{D_j=1\text{ for every }j\in I\}.
\]
A code generic for \(\mu\) has these empirical split frequencies,
even when started in the prescribed chart \(q\). In fact any
two-sided extension of a generic code has the correct averages
on finite windows, hence on continuous tests. The stationary
indicator discontinuities are contained in the equalities to
the child endpoints. These have probability zero since conditional
on the past the future law is dominated by a constant times \(\mu\),
whose projection is non-atomic in every chart by the near-fair
word bound (B2) of [bridges](bridges.md). The hypotheses for
\(\mu\) follow as in [multifractal §5](multifractal.md) at order
zero with constant cost. The actual initial chart changes the
test inputs by a uniformly vanishing amount as the history grows.
Bounding the error frequency by visits to shrinking neighborhoods
of the closed boundary sets proves the claim. The same proof applies
along any subsequence of empirical laws tending to \(\mu\).

By [the generic-code theorem (F8)](review-multifractal.md), at
almost every \(y\) the \(\mu\)-generic codes on the fiber have
dimension \(P_0/a\), the whole fiber dimension. For any sufficiently
large integer \(j\), \(d_{\{0,j\}}>0\). To see this prescribe a
plus followed by \(j-1\) minuses, and require a
terminal split. The entire resulting cylinder lies in the initial
overlap for large \(j\), by the uniform positive overlap and
contraction. A terminal split has uniformly positive conditional
probability: the terminal overlap contains a whole cylinder of
uniformly bounded depth for the fixed experiment by interval
covering and contraction. The Gibbs law has bounded positive
conditional probabilities for all such words. Consequently log
diameter differences of nested balls include \(aj\) for every
sufficiently large \(j\) and all are in \(a\mathbb Z\). Thus their
additive group has positive generator \(a\).

Having recovered \(a\), the maximal dimension identifies \(P_0\),
and hence \(k\). More generally \(d_I\) is exactly the unique
frequency whose level has full Hausdorff dimension on the tree.
Indeed the subset of paths with any other limiting frequency
has empirical limit laws bounded away from \(\mu\), after countably
exhausting by a common positive separation. To see a **strict**
dimension gap at a fixed distinct frequency, note that the
separation can be chosen uniformly at that frequency: a sequence
of long initial blocks with empirical laws tending to \(\mu\)
would have split frequencies tending to \(d_I\) by the same
boundary argument. Thus the fixed distinct frequency forces
eventual avoidance of one fixed neighborhood of \(\mu\).
Upper semicontinuity and uniqueness of the maximizing law give
\(\sup B(\rho)<P_0\) off that neighborhood, where
\(B(\rho)=h_\rho+\int\phi\,d\rho\). The uniform upper count of
[review-multifractal §5.5](review-multifractal.md) gives a
strict dimension gap. This identifies all the \(d_I\) on the
same unmarked metric space. No canonical probability on the
supplied tree was presumed.

### 1.3. A second pressure from repeating the split gap

Set \(I_n=\{0,k,2k,\ldots,nk\}\). Let \(P_k\) be pressure on
the full two-block shift with alphabet \(w_+,w_-\), of the
potential \(S_k\phi\) on their concatenations. The pressure unit
here is one whole block. By (C4) the event for \(I_n\) is exactly
a concatenation of \(n\) such blocks and a terminal split.
The latter has probability bounded below uniformly given the
preceding history, as above. Gibbs comparison and the partition
sum on the two-block shift thus give
\[
                 \lim_{n\to\infty}\frac1n\log d_{I_n}
                                 =P_k-kP_0.                     \tag{C5}
\]
Thus \(H_k=(P_k-\log2)/k\) is a second scalar observed on the
unmarked tree.

Write \(L_+=\phi(+^\infty)\) using the analytic, sign-symmetric
minor representative of [variational §2](variational.md). Both
\(S_k\phi-k L_+\) on these blocks and its parameter derivatives
are bounded uniformly in \(k\) on a fixed neighborhood of
\(r=1/2,e=0\). Indeed all but the first symbol of each block are
identical, and summing the geometric variations of the potential
and its derivatives to the end of the block costs a constant,
using reflection symmetry for both constant runs. The variational
formula for pressure therefore gives
\[
       |(H_k-L_+)(x)-(H_k-L_+)(x')|
                           \le C k^{-1}|x-x'|,
                     \qquad x=(r,e).                          \tag{C6}
\]
The derivatives of \(P_0,L_+\) at the origin are
\((2,-1),(2,-41/14)\) by the first-order expansion in \(e\).
On a small convex neighborhood their joint map has a positive
lower Lipschitz bound by uniform proximity of its derivative
to this nonsingular matrix. Inequality (C6) preserves injectivity
for all sufficiently large \(k\). If two experiments give the
same intrinsic statistics, they have the same \(P_0\) and so the
same chosen \(k\), hence the same \(H_k\) and the same \(r,e\).
The original sign probabilities of all words follow from the
minor formula (B1). This proves the equal-length theorem.

**Vanishing local errors.** Equation (C1) may be replaced by
[variational (V13)](variational.md) with both lengths equal to
\(a\). Use the chain metric there. Its deep split balls have
log radii with fixed bounded-gap increments approaching the true
increments. The finite limits of nested log differences generate
\(a\mathbb Z\) by the same positive-frequency argument. For each
fixed \(n\) one can therefore recognize \(I_n\) on a path at all
sufficiently deep splits by requiring descendants with log shifts
within \(a/4\) of \(jk a,\ 1\le j\le n\). These are bounded
depth gaps by eventual positive increments and so have vanishing
errors.

Count successes up to log radius \(N\) and divide by \(N/a\).
The cumulative log distortion on a prefix is \(o(n)\) uniformly,
so the frequencies and dimension arguments are unchanged.


## 2. Recovering commensurate clock information

Use either counting convention of [variational (V9)](variational.md),
now with lengths \(\ell m,\ell n\), where \(m,n\) are relatively
prime positive integers and \(\ell>0\). In the sign convention order
\(m\le n\). In the comparison convention \(m\) counts agreements,
\(n\) changes, in either order of size. Assume a fixed finite bound
\(M\) on the two integers and take the sufficiently weak window
depending on that bound. It is unnecessary to supply the actual
integers. The assumptions (V13) on distortion are again permitted.
At equal lengths use \(m=n=1\), common to the two conventions.
Use the pressure range of §1.

Write \(c\) for the single-step cost in integer units and \(D\)
for the dimension in these units. The group generated by the finite
limiting log differences of nested split balls is \(\ell\mathbb Z\).
Indeed every limit is in this group by (V13). A sufficiently long
initial word \(s(-s)^{j-1}\) puts all continuations in the initial
overlap inside the \(s\)-child. Prescribe it, let the preceding sign
be fixed as well, and require a terminal split. The event has positive
probability under every full-support near-fair Gibbs law considered
here, as in §1.2. Appending either one sign before the terminal
split still gives positive probability and adds exactly the desired
\(m\) or \(n\) to the elapsed cost. The three events occur infinitely
often along a generic code on a typical fiber; their finite limiting
differences generate both lengths. In the comparison convention the
step at a split position includes the comparison with its preceding
sign. The root's exceptional first-symbol convention has no effect.

Thus \(\ell\) is recovered, and \(D=\ell\dim_H E_y\) satisfies
\[
                  P(\phi-D c)=0 .                              \tag{C7}
\]
Here \(E_y\) denotes the unmarked fiber. This follows from
[review-multifractal §§5 and 7](review-multifractal.md) by maximizing
\(B(\rho')/\int c\,d\rho'\) over feasible laws.

Use the equilibrium input \(\eta\) of \(\phi-Dc\). It uniquely
maximizes this ratio and has strictly positive entropy excess.
The elapsed-time frequency of any finite split pattern at all
positive integer offsets is intrinsic as in §1.2, now per unit
integer cost. For example, let \(D_i\) denote the stationary split
indicators and let \(C_j\) be the integer cost of the signs from
position 0 through \(j-1\), with the indicated preceding sign.
The following quantities are intrinsic:
\[
 B_0=\frac{\Pr_{\widehat\eta}\{D_0=1\}}{\int c\,d\eta},
 \qquad
 B_s=\frac{\Pr_{\widehat\eta}\{D_0=1,\ D_j=1
                              \text{ for some }j:\ C_j=s\}}
                         {\int c\,d\eta},\qquad s\ge1 .          \tag{C8}
\]
Here and below conditional probability refers to the stationary
two-sided extension where appropriate. The frequencies are read
by counting occurrences up to a specified negative log diameter
divided by \(\ell\), and dividing by that same time budget.
Fixed offsets involving several hits, or counts of different
branches at a given offset, work in the same way. Indeed with
positive integer steps these tests use boundedly many future
positions, and the chart boundary exceptions have probability zero.
The pressure maximizer is a uniformly near-fair Gibbs law since
\(D=O(e^2)\) and \(M\) is fixed. The uniqueness of the maximizing
ratio gives the dimension gap for a different limiting frequency
as in §1.2. The argument with vanishing errors compares each fixed
integer offset to within \(1/4\) in these units at sufficiently
deep splits. No clock convention or individual signs are needed
to extract the frequencies.

### 2.1. Two different onsets of returns

Define
\[
     H=2P_0,\qquad K=\log_2(1/D),\qquad \bar c=(m+n)/2.
\]
In this section asymptotic comparisons are uniform as the window
is weakened, for the indicated finite set of candidate clocks.
Uniform pressure perturbation of the fair law in (C7) gives

\[
        P_0=D\bar c(1+o(1)),\qquad K=k+O_M(1).
\]
Indeed \(P_0/D\) lies between the expectations of \(c\) under the
two endpoint equilibrium laws of \(\phi-tc,\ 0\le t\le D\),
which converge uniformly to \(\bar c\). Write
\(b_*=\Pr_{\widehat\eta}(D_0=1)\).

**Return statistic.** For each fixed \(\lambda>0\),
\[
 \frac{\sum_{1\le s\le\lambda K}B_s}{K B_0^2}
    =
    \begin{cases}
    ((\lambda-m)_++(\lambda-n)_+)/2+o(1)&\text{sign clock},\\
    (\lambda-m)_++o(1)&\text{comparison clock}.
    \end{cases}                                                \tag{C9}
\]
In particular the sign case with \(m<n\) has two different slopes
after its first rise. All comparisons here are estimates used to
separate finitely many candidates in a fixed weak window. They
do not prescribe changing the given parameter.

**Proof.** The normalized Gibbs log probabilities of \(\eta\)
are \(-\log 2+O_M(e)\) in a common Hölder norm by analytic
perturbation at the fair law. Thus any event in \(O_M(K)\)
consecutive signs has probability within relative \(o(1)\)
of its fair independent probability. This follows by multiplying
the normalized one-step probabilities and using \(eK=o(1)\).
The same comparison holds for conditional cylinders given the
preceding infinite history, using the normalized potential on
the reversed process. One can also avoid that conditional assertion
by using the finite-window tests below.

Set
\[
        X_i=\sum_{d\ge1}{\bf1}_{z_{i+d}=z_i}2^{-d}.
\]
The split test \(D_i\) can be sandwiched by two finite tests
on the window \([i-L,i+k+L]\), \(L=\lfloor\sqrt k\rfloor\),
differing in probability by \(o(H)\). In both tests the necessary
condition is \(z_{i+1}=\cdots=z_{i+k-2}=-z_i\).

Indeed \(D_i\) compares the distance to the inner edge of the
sampled child with \(g_{p_i}\). Twice this distance is the sum
defining \(X_i\) with the dyadic coefficients replaced by
\(2^{-d}(1+O(e(k+L)))\) up to depth \(k+L\), by the positive
offset calculation of (C4). The remaining sum is \(O(2^{-k-L})\).
In the threshold \(2g_{p_i}\) the last \(L\) preceding signs suffice
up to \(o(H)\) by (T2), since \(S(p_i)\) there is uniformly
continuous and \(A\) is bounded below. Thus compare truncated
\(X_i\) with this approximate threshold plus or minus \(o(H)\),
adjusting for the relative errors. Both tests imply the stated
necessary condition by (C2)–(C3). Under fair signs the truncated
variable, given \(z_i\) and the preceding signs, is uniform on its
dyadic grid, of mesh \(o(H)\). This proves the error estimate and
\(b_*\asymp H\), including under \(\eta\) by finite-window comparison.

For \(j\ge k+3L\) up to \(O_M(K)\), the two bounding windows
are disjoint. Hence
\[
         \Pr_{\widehat\eta}(D_0=D_j=1)
                                =(1+o(1))b_*^2 .
\]
Each initial sign has half this probability up to \(o(b_*^2)\),
by reflection or by the finite tests. In the remaining range
\(k-1\le j<k+3L\), the two necessary runs are disjoint,
so each probability is \(O(H^2)\), and there are no hits at smaller
positive \(j\). These short-range terms are negligible in (C9).

Under the two disjoint tests, the first \(k\) steps cost
\(k c_*+O_M(1)\), where \(c_*\) is the length of the sign opposite
the starting sign for the first convention and the agreement
length \(m\) for the second. The remaining cost through \(j\) is
\((j-k)\bar c+o_{\Pr}(K)\), uniformly in the indicated range.

For this last estimate use the untested interior signs under the
fair law. Their single-site or neighbor costs have variance of
the sum \(O_M(K)\); boundary and excluded positions cost only
\(O_M(L)\). The finite-window squeeze transfers the estimate to
the joint split event under \(\eta\). The error remains negligible
on averaging \(O_M(K)\) positions. Thus for a fixed initial
orientation the number of terms contributing asymptotically is
\(K(\lambda-c_*)_+/\bar c+o(K)\), by bounding the cutoff first
within a fixed tolerance times \(K\) and then shrinking that tolerance.
Using (C8) gives (C9).

Testing finitely many \(\lambda\)'s, for instance the positive
half-integers and integers up to \(M+1\), separates all distinct
profiles by a fixed margin. This identifies the unordered lengths
and convention for every genuinely two-speed sign clock. For a
single onset it identifies \(m\) in the comparison clock, including
the equal case \(m=n=1\) treated provisionally as a comparison
clock. Only the change cost \(n\) remains to be identified.


### 2.2. Resolving the remaining change length

For a comparison clock, (C9) finds the agreement length \(m\).
Here we show that the early return probabilities determine \(n\)
among the finitely many choices. This includes distinguishing
the single-step clock. Put \(C_s=B_s/B_0\) and
\(J_{\rm ref}=\lfloor\log_2(1/D)\rfloor\).

For precision about boundary cases, suppose two fixed different
change lengths remain indistinguishable at arbitrarily weak strengths.
Take sequences of such pairs of experiments with identical observed
statistics and strengths tending to zero. They have identical \(D\).
For each integer \(u\) take subsequential limits of
\[
                2^{J_{\rm ref}} C_{mJ_{\rm ref}+u}.            \tag{C10}
\]
The description below proves these limits exist after the indicated
extractions. We work with the first **strictly positive limiting**
entry. This avoids mistaking a partial threshold with asymptotically
negligible weight for a whole forced block.

For a specified experiment along this sequence, extract limits of
\(A\) and \(2^{J_{\rm ref}}e^2\), both bounded above and away from
zero. Under a fair independent infinite preceding history \(p\)
put
\[
      Q(p)=\lim 2^{J_{\rm ref}+1}e^2(A-C S(p)).
\]
This function has a non-atomic distribution, also conditional on
the preceding sign. Indeed
\(S(p)=\sum_{i<j}256^{-i}8^{-(j-i)}p_i p_j\).
After fixing \(p_0\), at first disagreement in digit \(j\ge1\)
the term with \(i=0\) changes by \(2\cdot8^{-j}\). All other terms
with second index \(j\) contribute at most this times \(1/31\)
in absolute value, and later terms cost at most this times
\((1+1/31)/7\). Earlier terms coincide. Thus the map is injective
on each first-sign cylinder. Moreover \(\max Q/\min Q<1.01\)
by (C2).

Take the least integer \(a\) with
\(\Pr\{2^a Q(p)>1\}>0\) and write \(J=J_{\rm ref}+a\).

Thus \(Q_*(p)=2^a Q(p)\le2\) at every \(p\), by full support
and minimality, and \(\max Q_*>1,\ \min Q_*>0.99\).
The integers \(a\) need not be known and can differ for the two
candidates. All references to \(J\) below refer to a fixed offset
from the common \(J_{\rm ref}\) along the subsequence.

**Counting rule near the onset.** For \(s=mJ+O(1)\) only
\(j=J+O_M(1)\) can contribute to (C10), with constants also
depending on the fixed offset. Indeed the first \(k-2=J+O_M(1)\)
signs after the initial one are forced opposites, and the remaining
steps have strictly positive integer lengths. Depths below \(k-1\)
are impossible. Write \(j=J+l\). Encode positions \(1,\ldots,j-1\)
by the binary integer \(v\) with bit one precisely at positions
having the same sign as the initial symbol, most significant bit
first. For \(l\) fixed only bounded \(v\) need be considered. Given
a terminal split, the initial split test tends to
\[
                       2^l Q_*(p)>2v+1                         \tag{C11}
\]
by the same offset computation as (C4), with ambiguity at equality
of fair probability zero. Therefore \(l\ge0\) in a positive limiting
term. For \(l=0\) only \(v=0\) contributes. For \(l\ge1\)
necessarily \(v<2^l\); thus positions \(1,\ldots,J-1\) are
all opposite and there are \(l\) free final bits. The word with
\(v=0\) passes for every history when \(l\ge1\).

For each possible comparison on entry (agreement or change) and
each such word, the contribution to \(C_s\), divided by \(2^{-j}\),
converges to
\[
             b_v\Pr\{2^l Q_*(p)>2v+1\},\qquad
                              0.99<b_v<1.01 .                  \tag{C12}
\]

Crucially \(b_v\) is the same for either entry condition. To
verify the formula, under the fair law the preceding sign and
entry condition fix the initial sign, and then the prescribed
\(j\) signs cost \(2^{-j}\) conditional on the past. The
terminal split test from §2.1 has conditional probability
\(2g_{p_j}+o(H)\) uniformly given the preceding history, with
the comparison made using the two finite bounding tests.
Here \(S(p_j)\) tends uniformly to its value on a fixed final
pattern preceded by an infinite constant run. Changing the
entry condition reflects this whole limiting pattern, leaving
\(S\) unchanged. Divide by \(b_*=(1+o(1))2Ae^2\), using
\(\mathbb E_{\rm fair} S=0\), to obtain \(b_v\) in (C12).
The initial threshold test may be truncated to the last
\(\lfloor\sqrt k\rfloor\) prior signs up to vanishing error in
\(Q_*\). The distribution has no atom at the threshold. For
all the bounded \(l,v\) here the resulting fair joint probability
calculations transfer with vanishing relative error for each
bounding test by the \(O_M(K)\)-window comparison. A negligible
initial threshold strip costs \(o(2^{-j}H)\) in joint probability
by the terminal upper test. This justifies (C12), including zeros.

Put \(\Delta=n-m\ne0\), and \(d_0=1\) for \(\Delta>0\),
\(d_0=2\) for \(\Delta<0\). The cost of a word with \(b\) changes
including entry is \(mj+b\Delta\). At depth \(J+l\) one has
\(1\le b\le2+l\), since the initial run forces one change and
at most one more occurs on entry. Thus the first positive limiting
entry has elapsed index
\[
                       s_0=mJ+d_0\Delta .                      \tag{C13}
\]
Indeed for \(\Delta>0\) every extra digit costs at least \(m\)
relative to the minimum, and for \(\Delta<0\) at least \(n\).
Only the zero pattern at \(J\) with the cheaper entry contributes.

**The case \(m\ge2\).** At \(s_0+m\) there is always the
contribution of \(l=1,v=0\) with the cheaper entry, of size
between \(0.495\) and \(0.505\) in units of \(2^{-J}\).
Here and below such comparisons refer to the limiting normalized
coefficients, so \(2^{-J}\) shorthand means \(2^{J_{\rm ref}-J}\)
on the scale of (C10).

For \(\Delta>0\) there is no other contribution: \(l=0\) would
require \(\Delta=m\), excluded by coprimality, and \(b=1\) at
\(l=1\) forces just the zero word. For \(\Delta<0\), at \(l=0\)
the other entry costs \(m-n<m\) extra. At \(l=1\), \(b=2\)
permits also the final changed bit \(v=1\) with the other entry,
adding at most \(0.505\) in the same units. For \(l=1+u,\ u\ge1\),
an additional word must have
\[
             b=2+\frac{mu}{m-n}\le3+u .
\]
Thus \(u\) is a multiple of \(m-n\) and \(un\le m-n\). This
requires \(n=1,\ u=m-1\), and forces the maximal possible number
of changes, giving just one candidate of extra weight at most
\(1.01\,2^{-m}\). In particular the full coefficient lies between
\(0.495\) and \(1.263\) in units of \(2^{-J}\).

Suppose two candidates have the same first index \(s_0\) and
the same return profile. If their \(J\)'s agree, (C13) identifies
the sign of \(\Delta\), and then \(n\). Otherwise the bound just
proved requires their \(J\)'s to differ by precisely one. Write
\(J'=J-1\) and denote the second candidate by \(n'\).
The larger \(J\) needs extra weight at \(s_0+m\), so \(n<m\).
At the first index \(s_0\) equality requires the primed candidate's
initial acceptance probability in (C12) to be at most
\(1.01/(2\cdot0.99)\).

Consequently \(\max Q_*'\le1.01\), so the primed word \(v=1\)
at \(l=1\) is excluded by (C11).

If \(n'<m\), equality of (C13) gives \(n'=n+m/2>m/2\).
The only possible further positive entry strictly before
\(s_0+m\) in this candidate is \(s_0+m-n'\): \(l=1\) can
only use the zero word and \(2n'>m\) excludes \(l\ge2\).
But the first candidate necessarily has \(s_0+m-n\) from its
other entry at \(l=0\). This contradicts equality.

If \(n'>m\), equality of (C13) gives \(n'=2n\) and \(n>m/2\).
The primed candidate can only have \(s_0+n'-m\) strictly between
\(s_0\) and \(s_0+m\). Therefore \(m-n=n'-m\), forcing
\(m=3,n=2,n'=4\) by coprimality. In this case the ratio of the
mean thresholds \(\mathbb E Q_*/\mathbb E Q_*'\) is
\(2(m+n)/(m+n')=10/7\), using \(P_0\sim D(m+n)/2\).
It follows that \(\max Q_*<(10/7)(1.01)^2<1.5\). Thus the
first candidate has no extra \(v=1\) term at \(s_0+m\), and
\(n\ne1\) excludes the longer term. The coefficient is then too
small. This proves uniqueness for \(m\ge2\).


**The case \(m=1\).** Write \(c_i\) for the limiting coefficients
at \(s_0+i\) in units of \(2^{-s_0}\). Here \(s_0=J+n-1\) even
for \(n=1\), since at equal lengths both entries are counted.
The elementary bounds from (C11)–(C12) are
\[
 \begin{array}{c|c|c}
     n & c_0 & c_1\\ \hline
     1& 2 b_0 \Pr(Q_*>1)&[0.99,2.02]\\
     2& 2 b_0 \Pr(Q_*>1)& c_0+b_0\\
     n\ge3&2^{n-1}b_0\Pr(Q_*>1)&2^{n-2} b_0 .
 \end{array}
\]
The constants \(b_v\) can vary with the candidate. At equal
lengths for \(l=1\) there are at most two words per entry.
For \(n=2\) the other entry at \(l=0\) and the zero word at
\(l=1\) supply the second coefficient. For \(n\ge3\) only
the latter contributes. This distinguishes each \(n\ge4\)
from all the others.

For the three small candidates, mean thresholds are proportional
to \((1+n)2^{-(n-1)}\) at common \(s_0,D\), giving ratios
\(2:1.5:1\). If candidates 1 and 2 both fit, the first candidate
has \(\min Q_*>1\), so \(c_0>1.98\) and candidate 2 would have
\(c_1>2.97\), impossible. Candidates 2 and 3 are distinguished
the same way because the second candidate has full acceptance
in that comparison. For candidates 1 and 3, again the first has
full acceptance and \(c_0>1.98\). At \(s_0+2\) candidate 1 has
at most four words per entry, giving \(c_2\le2.02\). Candidate 3
has the other entry at \(l=0\) and the zero word with the cheaper
entry at \(l=2\), giving \(c_2\ge c_0+0.99\).

This last contradiction proves uniqueness. The subsequence argument
uses the finiteness of the possible integer pairs. If arbitrarily
weak windows still admitted two candidates with identical statistics,
fix the pair by a subsequence and take all the limits above. The
contradictions therefore give one sufficiently weak window for the
prescribed bound \(M\). Exact return frequencies were used; this
argument asserts no numerical tolerance for finitely sampled counts.

## 3. An exact second pressure for each identified clock

Now choose \(k\) by
\[
                  1.2\le 2^{k+1} D\bar c<2.4 .                 \tag{C14}
\]
The ratio \(P_0/(D\bar c)\) tends to one uniformly. Thus the
short-gap calculations remain valid, with the normalized threshold
between \(1.15\) and \(2.45\) and \(k>M+4\) after weakening the
window. The two possible block words are again \(w_s=s(-s)^{k-1}\)
before allowing for the one exception below.

Use a repeated positive integer elapsed gap \(b\), chosen as follows.

1. For a sign clock \(m<n\), take \(b=mk+n-m\). A pair of splits
   separated by this elapsed gap requires exactly \(k\) digits and
   the word \(w_s\) beginning with the more expensive sign. Conversely
   any such block preceding a terminal split gives an initial split.
   Indeed any physical length \(j\ge k-1\) needs both signs by
   the forced run. Lengths above \(k\) thus cost too much. At length
   \(k-1\), the same dyadic offset test forces a word with just
   the first sign and its opposite run. The number of expensive
   signs would have to equal \(1+m/(n-m)\), which is neither one
   nor \(k-2\).
2. For a comparison clock \(m<n\), other than \((1,2)\), take
   \(b=mk+n-m\) as well. Every eligible word changes at least once;
   at length \(k-1\) the required number \(1+m/(n-m)\) cannot
   equal one or two for this relatively prime pair. The only
   possibility is \(w_s\) at length \(k\), beginning in agreement
   with the preceding sign.

3. For a comparison clock \(n<m\), take \(b=mk+2(n-m)\).
   At length \(k-1\) the required change count \(2-m/(m-n)\)
   is less than one. At length \(k+u,\ u\ge1\), it must be
   \(2+mu/(m-n)\), at most \(3+u\) because the first \(k-2\)
   digits after the starting one are forced opposite. As before,
   coprimality forces \(n=1,\ u=m-1\) and maximal switching.
   This would put a sign matching the initial one at position
   \(k-1\), followed by strict alternation. The normalized edge
   distance is at least \(2.5-o(1)\): the matching sign alone
   gives 2 units, and when \(u=1\) the terminal split adds \(1/2\);
   when \(u\ge2\) the match at \(k+1\) adds \(1/2\).
   This exceeds the chosen threshold. The length-\(k\) word
   \(w_s\) beginning with a change is therefore forced.
4. For comparison clock \((1,2)\) take \(b=k+2\).
   Exactly two words are possible given the preceding sign.
   One has length \(k\), with the initial sign changing and
   all subsequent signs opposite to that initial sign. The other
   has length \(k+1\), beginning in agreement and again followed
   by its opposite run. Indeed the latter needs just one change
   and the former two. A length-\((k-1)\) word would need three
   changes, inconsistent with its forced form. Longer words cost
   too much. Both stated words make the initial test succeed given
   a terminal split, uniformly in the preceding history.

At equal lengths the two choices in §1 suffice, using \(b=k\).
In the cases with a single forced word the same oriented block
repeats, or the blocks alternate by the entry rule. In the case
\((1,2)\) the two choices have different first digits once the
preceding sign is given, so every finite concatenation can be
parsed uniquely with that initial sign. The number of options at
each step is a fixed \(d_*\in\{1,2\}\).

Let \(R_N\) be the intrinsic frequency per integer time of a
split and further splits at every elapsed offset \(b,2b,\ldots,Nb\).
Use pressure \(P_b\) on the full \(d_*\)-choice shift with
potential the sum of \(\phi\) over the first chosen block in the
concatenation. In the comparison case, set an initial preceding
sign arbitrarily. Changing it reflects the whole coded sequence;
the representative of \(\phi\) is invariant under that reflection.
Thus the potential over the next block is exactly read by the
shifted choice sequence, despite the carried sign. It is Hölder
for each fixed \(k\) by cylinder shrinkage in the concatenation.
We obtain
\[
                 \lim_{N\to\infty}\frac1N\log R_N=P_b-D b .      \tag{C15}
\]
Indeed given the required terminal split, all allowed blocks force
the earlier splits backwards. The terminal conditional probability
is bounded above and below at the fixed experiment. Each prescribed
word sequence has Gibbs weight comparable to the exponential of
its \(\phi\)-sum minus \(N D b\). The difference between counting
an entering comparison and an outgoing comparison costs one bounded
endpoint term. Sum over the \(N\)-step choices and average the
starting sign, using the same prefix domination. This proves (C15).
No restrictions on extra intervening splits are needed.

The data now give \((D,(P_b-\log d_*)/k)\). By the long-run
estimate (C6) the second coordinate differs from \(L_+\)
by a function with Lipschitz constant \(O(1/k)\), also for the
possible block of length \(k+1\), since that changes the sum by
one term with bounded derivatives. The first coordinate extends
analytically near the origin by (C7) with derivative
\((2,-1)/\bar c\) there. The same nonsingular derivative argument
as in §1.3 applies for every identified convention and integer pair.
The chosen \(k\) agrees for any candidates having the same intrinsic
data. This proves the following statement.

**Commensurate theorem.** For every finite \(M\) there is a weak
window in the range \(A\ge1/10\) in which one typical unmarked
metric fiber determines the two integer lengths up to their
common unit, that unit, the clock convention when the lengths
differ, and the actual stationary sign law.

The theorem allows precisely the unknown local log errors of (V13).
It includes the equal case, in which the two conventions have
identical meaning. It gives a uniform conclusion for each fixed
bound \(M\); it does not impose a universal bound on all rational
ratios.

## 4. Calibration, scope and an obstruction to a dimension-only inverse

### An unknown but fixed rational pair

There is also a single recovery rule not requiring a bound \(M\)
as numerical input. It succeeds eventually in the weak window for
**each fixed pair**, with the smallness threshold depending on that
pair. Use the recovered common unit and choose a candidate matching
the dimension and all split frequencies with least possible
\(\max(m,n)\), among experiments in a common initial weak window
with \(A\ge1/10\). Compare only the typical statistics calculated
above. This is an exact-data identification rule and not an
effective finite-data selection algorithm.

Indeed if the actual pair has height \(M\), every competitor with
height at most \(M\) satisfies
\[
       c e_{\rm comp}^2\le P_{\rm comp}(\phi)
                            \le M D .
\]
The first inequality follows uniformly by the pressure expansion,
and the second by (C7). Hence as the true strength tends to zero
such competitors must eventually lie in the weak window of the
height-\(M\) theorem. The true candidate is among them; the
least-height rule therefore returns its parameters. This does not
assert exclusion of arbitrarily large varying denominators at one
fixed strength.

If rationality itself is withheld, the group of limiting nested
log gaps used in §2 has rank two for incommensurate lengths, by
the same three positive-frequency events. Alternatively the rank
test of [variational §7](variational.md) uses only consecutive
split gaps. Thus in this pressure range the rank-one rule here
and the rank-two rule there do not need a supplied declaration
of the arithmetic type.


### Equal dimension, different split pressures

Even with the **same known exact unit** \(a=1\), a typical
fiber's dimension does not determine the parameters. For example,
take two distinct fixed values \(\rho=0.8,0.95\). At each such
value
\[
             P_0=A e^2+O(e^3),\qquad
             h_\nu-\chi_\nu=
                 \big(A-(3-1/5+1/252)/2\big)e^2+O(e^3)>0
\]
for small positive \(e\). The pressure expansion is analytic
with differentiated remainder by the minor representatives, so
at either value every sufficiently small \(p>0\) is attained by
a unique small \(e=(p/A)^{1/2}+O(p)\). Both resulting typical
fibers have Hausdorff and packing dimensions \(p\) and the same
one-step calibration. Their ordinary logarithmic counts of realized
words per digit also have rate \(p\): the upper bound follows from
the full prefix count and integration as in
[review-multifractal §5.5](review-multifractal.md), and the lower
bound from Hausdorff dimension. The same exponential rate holds
for cumulative genuine split counts through depth \(N\), since the
number of internal binary splits is one less than the number of
realized leaves.

Nevertheless (C3) chooses the same \(k\) for both, and (C6)
forces their measured split pressures in (C5) to differ. In fact
the gap between the recovered \(H_k\)'s is at least a fixed
positive multiple of \(\sqrt p\) at small \(p\), by the joint
lower Lipschitz estimate and the distinct leading coefficients in
\(e=(p/A)^{1/2}+O(p)\). Thus frequencies of repeats on the
unmarked tree carry parameter information absent from dimension
and ordinary growth even for the simplest clock.

The argument needs uniformly positive, nearly equal sibling
overlaps and uses that the overlaps are genuine interval overlaps.
It makes no assertion in the near-zero-pressure disconnected
regime. In particular replacing exact split tests by tests on
the convex hull alone there would not be justified.
