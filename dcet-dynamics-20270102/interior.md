# The interior gap exponent and its history staircase

Fix a sufficiently weak **positive** strength in the cosine experiment.
Approach the top of the disconnected region from within positive pressure.
All the estimates are deterministic. There is no exceptional history or
parameter. The support is \(K_q=T_q(\Sigma)\) with hull \([0,1]\), for a
finite, infinite or empty reversed history \(q\). Use the notation of
[the earlier phase-boundary chapter](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/phase-boundary.md),
\[
 \delta=\rho_U-\rho,\quad
 a=\kappa_1/\kappa_0,\quad \lambda=\kappa_2/\kappa_1,\quad
 \alpha=\frac{\log a}{\log\lambda},\quad
 N=\lfloor\log_\lambda\delta\rfloor,\quad
 b_*=\frac1{1-\alpha}.
\]
The eigenvalues in these constants are at the threshold. Thus
\(a\) is near \(1/2\), \(\lambda\) near \(1/8\), \(\alpha\) near
\(1/3\) and \(b_*\) near \(3/2\). Let \(R(q)\) be the initial run
length, with the values zero for the empty history and infinity for a
constant infinite history. Write \(G_q(J)\) for the supremum of lengths
of genuine open gaps of \(K_q\) meeting \(J\subset(0,1)\).

## 1. The sharp interior exponent

**Theorem IG.** On each compact \(J\subset(0,1)\), for every fixed
bound \(R(q)\le R_0\),
\[
              G_q(J)\le C(1+N)^C\,\delta^{b_*}.                 \tag{IG1}
\]
For \(J=[1/8,7/8]\) the matching lower bound
\[
              G_q(J)\ge c(1+N)^{-C}\,\delta^{b_*}               \tag{IG2}
\]
holds even for arbitrary histories. The constructed gap lies wholly in
\(J\). In particular the largest gap on this central window has
exponent \(1/(1-\alpha)\) for **each** fixed chart with finite
\(R(q)\), including the original forecast. The whole-hull exponent
in that situation is \(1+\alpha\). The difference is strictly positive.

The same interior exponent holds with a relative radius factor at every
scale on the protected bounded-run set. Precisely, take a run bound
\(K\) from [the protected-route theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md)
with the strict inequalities there uniform near \(\rho_U\), and let
\(y=T_q(z)\) with all runs of \(z\) shorter than \(K\). For some
\(r_0>0\) and all \(0<r\le r_0\), **uniformly also in** \(q,z\),
\[
 c (1+N)^{-C}\delta^{b_*}
 \ \le\ \frac1r
     \sup\{|g|:g\text{ a gap of }K_q,\ g\subset(y-r,y+r)\}
 \ \le\ C(1+N)^C\delta^{b_*}.                                  \tag{IG3}
\]
Thus the same law describes porosity on a set of dimension
\(\ge1-O(\epsilon^4)\). The bound concerns actual complementary
intervals after all competing branches have been taken into account.

### Estimates used

Child ratios are in \([0.49,0.51]\). Write \(g_p\) for the signed
relative child gap and \(o_p=(-g_p)_+\) for overlap. By (PB4),
(PB5), (PB9) in the cited phase-boundary chapter, for constants
depending only on the fixed strength, uniformly in histories,
\[
\begin{split}
 c\lambda^{R(p)}-C\delta &\le o_p\le C\lambda^{R(p)},\\
 (g_p)_+ &\le C\delta,\qquad
 g_p>0\ \Longrightarrow\ R(p)\ge N-C,\\
 R(p)\ge N+C_0 &\ \Longrightarrow\ g_p\ge c\delta,\\
 W_{s^m}(p)&\asymp a^m\qquad(0\le m\le 3N).
\end{split}                                                     \tag{IG4}
\]
Here \(W_w\) is normalized cylinder width, \(s\) either sign.
For the empty history the strict threshold overlap gives the stated
comparison with \(\lambda^0\). In the first upper bound we used
monotonicity of the signed gap near the threshold. For the last bound
the moving eigenvalue ratio satisfies \(a_\rho/a=1+O(\delta)\),
so powers through \(3N\) differ by bounded factors. For longer runs
one can always truncate to a shorter run to obtain a width upper
bound.

### A choice that controls all earlier switches

Take the midpoint of a true gap. Starting in the unit hull, whenever
one or both child hulls contain it, choose a containing child
**farthest from its inner endpoint**, measuring the distance of the
midpoint to that endpoint. Stop if neither contains it. This process
ends because hull widths tend to zero and hull endpoints are realized.
The entire true gap is contained in the positive formal gap at the
stopping word. At every earlier split the chosen distance is at least
half the overlap, in the units of the parent hull. Indeed the two
distances add to the overlap when both choices are possible. When only
one is possible its distance is at least the full overlap.

Suppose a letter \(s\) on this path is followed by a run of at least
\(m\) opposite letters, \(m\le N\). If the parent just before \(s\)
has reversed history \(p\), the inner endpoint of the \(s\)-child is
retained through those \(m\) opposite steps. The distance just chosen
is at most \(C a^m\) by (IG4). Hence
\[
              R(p)\ge \alpha m-C_1 .                           \tag{IG5}
\]
Indeed \(\lambda^{R(p)}\lesssim a^m+\delta\lesssim a^m\).
It matters that this estimates the history **before** the letter
\(s\). If \(s\) was a singleton run the long preceding run may have
the other sign. This causes no loss because the charged runs below
are disjoint.

### Iterating backwards

For a gap meeting \(J\), the midpoint stays in a fixed compact
subinterval of \((0,1)\) by (IG4). The first input run has bounded
length \(B_J\), since an initial \(m\)-run stays within \(0.51^m\)
of an exterior endpoint. As long as \(R(q)\le R_0\), a terminal
history run longer than \(H=B_J+R_0+2\) lies entirely in the input
and starts strictly after the first run.

Begin at the stopping word with a terminal run of length at least
\(m_0=N-C_2\), rounded down, by (IG4). Take \(C_2\) large enough.
Whenever the prescribed length \(m_i>H\), charge the last \(m_i\)
letters of this terminal run, discard the **whole** run and the
single letter immediately before it, and continue on the remaining
prefix. At the new end the history has a run of length at least
\[
                 m_{i+1}=\lfloor\alpha m_i-C_1\rfloor
\]
by (IG5). The argument includes a remaining prefix ending partway
through an earlier run. Use the same path and the original midpoint
at every step. All charged blocks are disjoint and constant.
There are \(O(\log(2+N))\) steps and their total length is at least
\[
                 N/(1-\alpha)-O(\log(2+N)).                    \tag{IG6}
\]
This follows by \(m_i=\alpha^iN+O(1)\) with a uniformly bounded
error and a bounded geometric tail once \(m_i\le H\).
Multiply the width upper bounds in (IG4) on the charged blocks,
using factor one on any discarded parts. The final formal gap
costs an additional \(C\delta\). Since \(a^N\asymp\delta^\alpha\),
this proves (IG1).

### Building an economical protected path

We give details of the converse because sending successive runs up by
one at a time would cost order \(N^2\) letters. At a switch from a run
of length \(k\) to an opposite run of length \(m\), the overlap just
before the last letter of the \(k\)-run is at most \(C\lambda^{k-1}\).
The next return to the first sign, or a positive gap immediately after
the \(m\)-run, stays at least \(c a^m\) away from the indicated inner
endpoint in those parent units. This uses (IG4) and the lower bound
on each child width and on the distance lost at a return. Thus an
additive margin depending only on the fixed strength suffices,
\[
                   k\ge \alpha m+C_3 .                         \tag{IG7}
\]
Inside a run no other sibling can interfere because relative overlap
is uniformly small.

Build the final runs backwards starting from \(N+C_0\), taking
predecessors \(\lceil\alpha m+C_3\rceil\) until the first length
at most a large fixed \(M\). Choose \(M\) so the rule strictly
decreases above \(M\). There are \(O(\log(2+N))\) such runs of
total length at most \(N/(1-\alpha)+O(\log(2+N))\).
To reach the first length of this list from a short initial run,
use successive opposite runs increasing by one. These finitely
many switches are protected by the original estimate
\(C\epsilon^4 b^{k-1}<0.49^{k+3}\), \(b\) near \(1/8\),
in [the protected-route proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md).
The same proof protects any earlier bounded runs shorter than \(K\).
One may start with a fixed alternating prefix to keep the final gap
in \([1/8,7/8]\), for instance the prefix \(-+-\), whose hull is
near \([1/4,3/8]\). Use the last run of the prefix as the first run
of the increasing list. The initial run length of \(q\) can only
improve the estimates when it extends a run. All ancestors therefore
miss the final positive gap. Its width lower bound in (IG4) gives
(IG2) by multiplying the block widths.

For the lower bound of (IG3) copy the protected address through its
first cylinder of width at most \(r/2\). Start the increasing list at
the length of the final copied run, taking \(M\) large enough that the
first run of the backwards list exceeds \(K\). Previous switches of
the copied path stay protected. This gives a gap inside the ball of
the claimed size. For the upper bound, bounded runs give a constant
\(d>0\) such that after any prefix the normalized remaining point lies
in \([d,1-d]\). Stop instead at first width at most \(5r/d\), so
the width is at least \(2r/d\). For \(r_0\) small enough this prefix
contains a switch, hence the descended history has run length at
most \(K\). The ball lies in the middle \([d/2,1-d/2]\) of that
cylinder in normalized units. Every whole-support gap in the ball
is contained in a gap of the cylinder support, so (IG1) applies.

## 2. A staircase in the initial run length

Set \(J_0=[1/8,7/8]\), \(G=G_q(J_0)\), and
\[
               A_k=\frac{1-\alpha^k}{1-\alpha},\qquad k\ge0 .
\]
There are \(C,D>1\) independent of \(q,N,k\) such that
\[
\begin{array}{lll}
 R(q)\ge\alpha^kN+D &\Longrightarrow&
          G\ge C^{-k-1}\delta\, a^{A_kN} \quad(k\ge0),\\
 R(q)\le\alpha^{k-1}N-D &\Longrightarrow&
          G\le C^{k+1}\delta\, a^{A_kN} \quad(k\ge1).
\end{array}                                                      \tag{IG8}
\]
The first bound is needed only for \(\alpha^kN\) above a fixed large
constant. Below it one can use the construction for (IG2), increasing
\(C\) in (IG8) to absorb its polynomial factor since then
\(k\gtrsim\log N\). For \(k=0\) the upper bound \(G\le C\delta\)
always holds.

For the upper bound use exactly \(k\) iterations of (IG5).
All the required lengths are \(m_i=\alpha^iN+O(1)\),
\(0\le i<k\). The upper hypothesis ensures all of them exceed
\(R(q)+B_{J_0}+2\) after choosing \(D\) large. The product of the
width costs gives the result. For the lower bound \(k=0\) use the
root gap. For \(k\ge1\), in the range where \(\alpha^kN\) is large,
construct the \(k\) terminal runs with lengths \(\alpha^iN+O(1)\)
as in (IG7). Start with one opposite letter before this list.
At that first split the overlap is at most \(C'\lambda^{R(q)}\).
It misses the final gap since the latter stays at least
\(c'a^{\alpha^{k-1}N+O(1)}\) from the inner endpoint of the first
child and \(R(q)\ge\alpha^kN+D\). That endpoint and the entire
long opposite-run cylinder are in \(J_0\). Every later split is
protected by the previous proof.

Consequently if \(R(q)/N\to u\) in the indicated open ranges, the
exact central gap exponent is
\[
 \lim_{\delta\downarrow0}\frac{\log G}{\log\delta}
   =\begin{cases}
       1,&u>1,\\
       1+\alpha A_k,&\alpha^k<u<\alpha^{k-1},\quad k\ge1,\\
       1/(1-\alpha),&u=0 .
     \end{cases}                                                 \tag{IG9}
\]
For \(u=0\) take any fixed \(k\) in the upper bound, then let
\(k\to\infty\) and use (IG2). At the other step edges the estimates
retain a bounded uncertainty in the initial run length. This staircase
differs from the continuous interpolation for the largest gap over
the full hull in (PB1).

### Stationary moments

For any of the history laws of Theorem B in
[the phase-boundary chapter](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/phase-boundary.md),
let \(d=S_U\) for width equilibrium or \(d=p_0\) for the sign law.
Their only property used here is
\(\Pr(R(q)\ge j)\asymp a^{dj}\) uniformly up to \(N+O(1)\).
For \(p>0\),
\[
 \lim_{\delta\downarrow0}\frac{\log\mathbb E[G^p]}{\log\delta}
     = p+\alpha\min\{p/(1-\alpha),d\}.                           \tag{IG10}
\]
For \(p>(1-\alpha)d\) one has the stronger comparison
\(\mathbb E[G^p]\asymp\delta^{p+\alpha d}\).

Indeed separate \(R(q)>N-D\), and then the successive layers
\(\alpha^kN-D<R(q)\le\alpha^{k-1}N-D\). Stop as soon as the
lower threshold is negative. The upper contributions are bounded by
\[
             C_p^{k+1}\delta^p a^{N(p A_k+d\alpha^k)}
\]
including \(k=0\) for the initial layer. There are \(O(\log(2+N))\)
layers. The exponent in parentheses is the convex combination of
\(p/(1-\alpha)\) and \(d\) with weights \(1-\alpha^k,\alpha^k\).
The lower contributions needed for logarithmic equivalence follow
from (IG2) and from \(R(q)\ge N+D\). When \(p>(1-\alpha)d\), all
layers \(k\ge1\) pay a uniform extra exponential factor, proving the
comparison. No sharp logarithmic prefactor at equality is claimed.

### A nonconstant periodic law for the large moments

One can retain the exact leading coefficient in the large-moment
range for the actual stationary sign history. Use the slightly
enlarged central window \(J_1=[1/10,9/10]\), so its boundaries
avoid all the relevant dyadic centers. All the preceding bounds
hold for \(J_1\) by the same proof. Put \(d=p_0\) with \(a^d=\kappa_0/2\).
For \(p>(1-\alpha)d\) there is a strictly positive continuous
one-periodic function \(P_p\), constant on no interval, such that
\[
 \mathbb E_\nu G_q(J_1)^p
      =\delta^{p+\alpha d}
        \big(P_p(\log_\lambda\delta)+o(1)\big).                  \tag{IG11}
\]
Here \(\nu\) may be taken at the threshold or at the moving
parameter. In particular this describes the mean.

For \(s=\pm\) let \(\omega_s\) be the finite measure on histories
\(u\) beginning in \(-s\) defined by the weak limit
\[
 (a^d)^{-m}\Pr_\nu\{q=s^m u,\ u\in\cdot\}\ \longrightarrow\
 \omega_s
\]
at the threshold. To check it on a cylinder \([v]\) beginning
in \(-s\), use
\[
 2^{-|v|}\langle e_0,(M_s/\kappa_0)^m M_v e_0\rangle
     \longrightarrow 2^{-|v|}\langle e_0,\Pi_s M_v e_0\rangle
\]
with the top spectral projection \(\Pi_s\). Compactness and
the positive run-mass comparison give the assertion and positive
total mass. The same limit holds at the moving parameter for
\(m=N+O(1)\), since the change of the leading exponential factor
is \(1+O(\delta N)\).

Let \(B_s(u)\) and \(A>0\) be the coefficients of (PB7)–(PB8),
and let \(w_{s,j}=W_{s^j}(s^\infty)\) at the threshold with
\(w_{s,0}=1\). Write \(t=\log_\lambda\delta-N\). For a history
\(q=s^{N+l}u\) with fixed integer \(l\), uniformly in \(u\)
beginning with \(-s\),
\[
 \frac{G_q(J_1)}{\delta}
 =\max_{0\le j\le2}
   w_{s,j}\big(A-B_s(u)\lambda^{l+j-t}\big)_+ +o(1).            \tag{IG12}
\]
In fact a revealing word other than a continuation \(s^j\)
must finish with a new run of length at least \(N-O(1)\), and
its gap is \(O(\delta a^N)\). Positive formal gaps at \(s^j\)
are genuine by the exterior route. Their centers for \(j=0,1,2\)
are close to \(1/2,1/4,1/8\) or their reflections, so all three
are in \(J_1\) for sufficiently weak strength. The centers for
\(j=3\) and all the hulls for \(j\ge4\) miss \(J_1\).
Now (IG12) follows from (PB7), uniform convergence of the
derivatives at a constant history, and convergence of the three
widths.

Consequently one can take
\[
 P_p(t)=\sum_{s=\pm}\sum_{l\in\mathbb Z}a^{d(l-t)}
 \int\!\left[\max_{0\le j\le2}
   w_{s,j}\big(A-B_s(u)\lambda^{l+j-t}\big)_+\right]^p
                                                         d\omega_s(u).
\]
The negative tail vanishes and the positive one converges
geometrically on compact \(t\)-sets. The same tail passage
in the expectation follows from the run bound at \(N+l\)
for each fixed positive cutoff \(l\), and from the negligible
layers \(k\ge1\) of the proof of (IG10) at the other end.
Weak convergence on the remaining finite list suffices uniformly
in \(t\in[0,1]\) by continuity and compactness. Index translation
gives periodicity, and large \(l\) gives strict positivity.

For nonconstancy set \(X=\lambda^{-t}\). The ranges of the
functions \(B_s(u)\) are compact nowhere dense sets of dimension
strictly below one. Indeed the eigenprojection calculation of
(PB7) writes \(B_s\) as a smooth function of the normalized plane
\(V_2(u)\), with leading denominator bounded away from zero.
The contraction \(\le0.14\) for the plane gives the dimension
bound by the \(2^m\) prefix cover. On any compact subinterval
of \(X>0\), changes of the active affine expression inside the
maximum can occur only on a finite union of constant multiples
of reciprocal ranges of \(B_s\). This follows by solving either
an equality of the three affine expressions or equality to zero.
For large \(l\) the first expression strictly wins, and for very
negative \(l\) they all vanish.

If \(P_p\) were constant on an interval, pass to a smaller interval
of \(X\) avoiding that finite union. For each \(s,l,u\) freeze the
active expression there, including the identically zero choice.
The frozen sum divided by its common factor \(X^{\alpha d}\)
extends real analytically down to \(X=0\) with bounded limit.
Indeed every active positive affine expression stays positive
as \(X\) decreases, uniformly away from zero on any smaller
initial closed interval and down to zero, and the tail converges
normally also in a small complex neighborhood. Constancy would
make this bounded analytic continuation equal to a positive
multiple of \(X^{-\alpha d}\), which is impossible.

## 3. Fixed parameters force persistent reversals of any interval rule

This part uses an arbitrary fixed weak parameter below \(\rho_U\).
The phenomenon is strongest at \(S>1\), where the support has positive
length. At each input word pick **any one cut** between the two inner
endpoints when the children overlap. Choose the left child below
the cut and the right child above it. In a separation choose the
unique containing child or fail in the open hole. Ties can be
resolved either way. The cuts can vary arbitrarily with the word
and the starting chart. This includes the midpoint rule of §1,
both extreme priorities and completely nonstationary rules.

**Theorem GR.** There are \(\eta,\zeta>0\) depending on the fixed
experiment but uniform in the rule and the starting chart. Outside
a subset of \(K_q\) of Hausdorff dimension at most \(1-\zeta\),
**every** address of the point has lower asymptotic frequency at
least \(\eta\) of choices opposite to the rule. These are choices
where both hulls are available and the address uses the other child.
For any one prescribed rule the exceptional set can depend on that
rule. A common exception of the same dimension suffices for countably
many prescribed rules.

The points represented without reversals have upper box dimension
bounded away from one. In particular no interval of the support can be
decoded by a single rule of this type, even allowing a sublinear
number of reversals depending on the point. The strict dimension
loss holds for the set of successful points itself, independently
of the law assigned to them. We count hull choices. The result does
not say the first-choice branch would have had an infinite continuation.

### Proof

Fix the starting chart and one rule. Keep both possibilities at
equality for an upper estimate. For every word \(w\) let \(D_w\)
be the points of the unit hull following the rule through \(w\).
These are closed intervals, possibly empty or singletons. At each
depth they have disjoint interiors. They sit inside the full image
hulls \(I_w\) of widths \(W_w\). Define
\[
 V_n=\sum_{|w|=n,\ D_w\ne\varnothing}W_w,\qquad
 M_n=\sum_{|w|=n}|D_w|.
\]
In particular \(M_n\le V_n\) and \(M_{n+1}\le M_n\).
Call a node wide if \(|D_w|\ge W_w/20\) and
let \(U_n\) be the sum of its full widths at depth \(n\).

**A loss in wide nodes.** There are a fixed integer \(B\) and
\(c>0\) such that
\[
                   M_{n+B}\le M_n-c U_n .                       \tag{IG13}
\]
Indeed every interval of length \(1/20\) in the normalized hull
contains an open subinterval of length \(c\) missing even the
union of all depth-\(B\) hulls, uniformly in the chart. To see this,
at sufficiently weak strength the depth-nine cylinder hulls are
uniformly close to the corresponding dyadic intervals by the child
ratio estimates tending to \(1/2\). One such cylinder is wholly in
the test interval, since \(1/20\) exceeds several level-nine mesh
lengths. All nine digits are protected against the maximal overlap
by taking the window weak enough. Starting at its last run, increase
opposite runs by one to a common finite length at which there is a
positive relative gap bounded below in every history ending with
that run in the input order. This uses the same protected construction
as §1 and the strict inequality \(\rho<\rho_U\) at the fixed parameter.
The resulting gap avoids every earlier sibling hull and both new
children, so finite depth suffices. Its length is bounded below by
the final relative lower bound times \(0.49\) to a fixed power.
Apply inside each wide \(D_w\) after rescaling. This proves (IG13).

**A contraction in narrow nodes.** If \(|D_w|<W_w/20\), there
are at most two nonempty descendants two levels later. If both
immediate children are used, the normalized interval meets the
split near \(1/2\). In each child the remaining domain lies within
\((1/20+0.02)/0.49<0.15\) of its inner endpoint. Thus only one
grandchild on either side is possible. If only one child is used the
claim already holds. In particular
\[
                V_{n+2}\le \theta V_n+2U_n,
                 \qquad \theta=2(0.51)^2<1.                    \tag{IG14}
\]
Counting singleton domains here also accounts for exact ties.

Summing (IG13) over \(n\ge m\) gives
\(\sum_{n\ge m} U_n\le B M_m/c\) by telescoping.
Summing (IG14) first over finite ranges and using
\(V_{m+1}\le1.02V_m\) therefore gives
\[
        H_m:=\sum_{n\ge m}V_n\le C V_m,\qquad
        H_{m+1}=H_m-V_m\le (1-C^{-1})H_m.
\]
Hence \(V_n\le C e^{-c_1 n}\) with uniform constants, including
when the rule is restarted at any node with a full incoming hull.

For the set following the rule forever, stop at the first hull
width at most \(t\). The sum of the stopped widths is at most
\(H_{\lfloor\log t/\log0.49\rfloor}\), since no shorter prefixes
can be stopped. All those widths exceed \(0.49t\). This proves a
uniform upper box bound strictly below one. The same calculation
after restarting at any active node controls that subtree.

Now allow a specified set of \(j\) arbitrary positions in the first
\(n\) steps. Between them apply the preceding estimate to the full
incoming hull, discarding any earlier clipping. At an arbitrary
position use both children at a total width cost at most \(1.02\).
Multiplication gives a total width at most
\[
              C^{j+1} (1.02)^j e^{-c_1(n-j)} .
\]
There are at most \(\exp(n h_2(\eta))\) subsets of size at most
\(\eta n\), for \(0<\eta<1/2\) and binary entropy \(h_2\) in nats.
Taking \(\eta\) small enough, the full collection of candidate
words has sum of widths \(O(e^{-c_2 n})\) for some \(c_2>0\).
Raising widths to \(1-\zeta\) costs at most \(0.49^{-n\zeta}\).
Choose \(\zeta\) to keep the series summable. Covering the limsup
over all \(n\) proves GR.

### Consequences for the geometry of overlap

Take the two rules always preferring opposite signs. After excluding
the countable collection of finite hull endpoints, almost every
point of \(K_q\) has the following property when \(S>1\). Along
**every** address there is a positive lower frequency of strict
hull overlaps traversed through the left child and a positive lower
frequency traversed through the right child. One can require the
same for traversing by the child closer to its inner endpoint
using the midpoint rule. All the claims have the Hausdorff
exception bound of GR.

More generally, allow a separate prescribed rule for each precision
\(n\), even a family of at most \(e^{c_2 n/2}\) rules at that
precision. The same proof with a smaller \(\zeta\) excludes all of
them with at most \(\eta n\) reversals for every sufficiently large
\(n\) at each point outside the exceptional set. Thus covering any
positive-length part of the support by such inverse procedures
requires exponentially many choices of rule at finite precision,
or a linear budget of reversals. This claim only concerns the
specified interval rules. It is compatible with measurable
selection using a full membership test on the continuation sets.

## 4. An exact interval criterion for any bounded number of cuts

The previous argument admits a wider alternative. Fix an integer
\(m\ge1\). Inside each overlap one may now alternate between the
children according to at most \(m\) cuts, in any order, chosen anew
at every word. Use the unique containing child away from the overlap.
Formally subdivide the closed overlap into at most \(m+1\) closed
intervals labeled by children, allowing zero lengths, and take the
union with the forced outside parts closed up to the two endpoints.
At seams either indicated choice is allowed. This convention is
compact and only affects a countable set of point tests for a fixed
rule. With one interior cut this larger class can include a reversal
of the usual preferences in §3.

**Theorem GI.** Exactly one of the following alternatives holds at
the fixed parameter for this \(m\).

1. Some infinite history admits such a rule representing a whole
   nondegenerate interval with no reversals.
2. The exponential loss estimate, upper box bound and positive
   reversal-frequency conclusion of GR hold uniformly for **all**
   charts and all such rules, including rules chosen separately for
   each finite horizon.

In particular, a single chart allowing dimension one through a
bounded number of cuts per word forces a literal interval in a
possibly different infinite chart. It suffices to have subexponential
loss of the total widths of the active hulls along a subsequence
of horizons, with the chart and the rule allowed to vary. There
is no pressure or genericity assumption in this implication.

### Compactness gives loss on any fixed interval scale

Suppose item 1 fails. For each \(l>0\) there are \(B(l),c(l)>0\)
and a minimum history length \(n_0(l)\) such that, on every interval
of length \(l\) in the unit hull, at least length \(c(l)\) cannot
be followed through \(B(l)\) steps. This holds for all the rules and
all histories of length at least \(n_0(l)\), including infinite ones.
Otherwise take depths and history lengths tending to infinity with
lost length tending to zero. Pass to a common subsequence of converging
intervals, histories and cut arrays at every fixed word, using compact
intervals for cut fractions and finitely many labels per node. At a
limit touching allow either child at the contact. For each fixed
depth the possible paths have closed graph in these variables by the
closed interval convention and chart continuity. Thus any point
missing at that depth would exclude an open neighborhood eventually,
contradicting the loss bound on the approximants. The entire limit
interval admits paths through all depths. Finite branching supplies
an infinite path for each point, contradicting the hypothesis.

### Many tiny components cannot evade the loss

Now \(D_w\) can be a finite union of intervals. Retain \(V_n,M_n\)
from GR and define the weighted count
\[
                 C_n=\sum_{|w|=n} W_w\,\#\pi_0(D_w),
\]
where \(\#\pi_0\) counts connected components, including singletons.
There is a constant \(D_m\) such that
\[
                 C_{n+1}\le 0.51 C_n+D_m V_n .                  \tag{IG15}
\]
Indeed any one parent has only \(O(m+1)\) new seams. Apart from
components meeting a seam or the boundaries of a central gap,
each existing component produces at most one descendant component.
There are at most \(O(m+1)\) exceptional components and their
total extra pieces are \(O(m+1)\) by subdivision at the seams.
Multiply by the upper child ratio. This bound does not grow with
the number of cuts accumulated from earlier nodes.

Choose a large integer \(b\) and put \(l=0.49^b/30\). Let \(U_n\)
sum the full widths of words with at least one component of \(D_w\)
of length at least \(l W_w\). The preceding loss on intervals gives
\[
                  M_{n+B(l)}\le M_n-c(l)U_n
                   \quad(n\ge n_0(l)).                         \tag{IG16}
\]
Starting with any shorter component, the normalized diameter of
all its descendants within any one descendant word remains below
\(1/20\) for the next \(b\) steps. The two-step argument of
(IG14) applies to this diameter, regardless of the number of
pieces. Whenever both signs occur, all the values lie close
to the split, so the next letter is forced on each side.
The total descendant widths from this one component are at most
\(2\theta^{\lfloor b/2\rfloor}W_w\). Summing with possible
overcounting and using all words from the wide nodes gives
\[
         V_{n+b}\le 2\theta^{\lfloor b/2\rfloor} C_n
                          +1.02^b U_n .                         \tag{IG17}
\]

For finite sums from \(n=j\ge n_0(l)\) through \(L\), (IG15) gives
\(\sum C_n\le C'(C_j+D_m\sum V_n)\) with absolute \(C'\).
Fix \(b\) so that \(2\theta^{\lfloor b/2\rfloor} C'D_m<1/2\).
By (IG16), \(\sum U_n\le B(l) M_j/c(l)\).
Sum (IG17), bounding the omitted \(b\) initial terms by a constant
times \(V_j\) using \(V_{n+1}\le1.02V_n\), and absorb the term
with \(\sum V_n\). Passing to infinite sums yields
\[
                 \sum_{n\ge j}(C_n+V_n)\le C''(C_j+V_j).
\]
The tail recurrence from §3 proves uniform exponential decay.
The finite initial delay has bounded cost by (IG15) and the bound
on \(V_{n+1}\). The same argument therefore restarts uniformly at
every word. Stopping at mesh \(t\) or allowing occasional reversals
as in GR proves item 2. Item 1 precludes it by the length of the
interval, finishing the proof.

### A quantitative lower bound on the necessary number of cuts

In the disconnected weak window, item 2 actually holds for
\[
                            m\le c_*\epsilon^{-4}               \tag{IG18}
\]
with an absolute \(c_*>0\) for all sufficiently small positive
strengths. The resulting dimension loss and reversal frequency
can still depend on the fixed parameter. Thus even if intervals
exist, any rule representing a whole one requires at least order
\(\epsilon^{-4}\) cuts at some word.

Let \(l_-=1/2-C_1\epsilon^2,\ l_+=1/2+C_1\epsilon^2\) bound
child ratios and let \(C_2\epsilon^4\) bound the absolute signed
relative gaps. Choose a sufficiently large absolute \(A\) and take
\(b\) largest with \(l_-^b\ge A\epsilon^4\). Then
\(l_+^b\le 2l_-^b\le C A\epsilon^4\) since
\(\epsilon^2 b\to0\). Use \(l=l_-^b/30\).

The finite-depth loss (IG16) now holds without assuming failure of
item 1. Every interval of length \(l\) contains a full hull of
depth \(b+10\). Indeed its midpoint is within \(C_2\epsilon^4\)
of a support point by the formal gap bound, and the depth-\((b+10)\)
hull through this point has length
\(\le 2l_-^b(0.51)^{10}<l/4\). All \(b+10\) digits are protected
when \(l_-^{b+12}>2C_2\epsilon^4\), ensured by the initial
choice of \(A\). Extend to a protected positive gap exactly as in
(IG13), at a uniformly finite depth for this fixed parameter.

Furthermore a component of initial relative length \(<l\)
can branch at most once over \(b\) levels. If it first branches
after \(i<b\) steps, its current relative diameter is at most
\(l/l_-^i\). In either child its points lie close to the inner
endpoint, and by following the endpoint their relative distances
through the remaining levels stay bounded by
\[
         (l/l_-^i+C_2\epsilon^4)/l_-^{b-i}
           \le 1/30+C_2/A<0.1 .
\]
This proves inductively that those subsequent steps are forced.
Hence \(2l_+^b\) replaces \(2\theta^{\lfloor b/2\rfloor}\) in
(IG17). Since \(D_m\le C(m+1)\) in (IG15), the absorption argument
applies for (IG18) on taking \(c_*\) small enough.

### Scope

These statements separate three issues. The scale in IG is the size
of genuine gaps on a compact window as the parameter moves. GR is
a fixed-parameter obstruction for choosing children by interval cuts.
GI converts lack of exponential loss for bounded cuts into a whole
interval. A general exact inverse selector can have arbitrarily many
alternations at a single split. We have not proved that a chart
containing an interval must admit bounded cuts, or decided the full
stationary Baire alternative below \(\rho_U\).
