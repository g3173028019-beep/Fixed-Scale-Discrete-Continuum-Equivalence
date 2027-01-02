# The largest true gaps at the upper transition

Fix a sufficiently small **positive** cosine strength throughout.
Let \(\rho=\rho_U-\delta\), \(\delta\downarrow0\) from the
disconnected positive-pressure side. Only the heat parameter moves.
For a finite or infinite chart \(q\) put \(K_q=T_q(\Sigma)\)
and denote its largest genuine open complementary interval within
the unit hull by length \(G_q(\delta)\). Formal jumps covered by
other branches do not count.

Write \(\kappa_0>\kappa_1>\kappa_2\) for the three largest eigenvalues
of the symmetric positive-letter matrix
\(M_+=K^{1/2}(1+\epsilon f)K^{1/2}\) of [the Fourier proof](bridges.md)
at \(\rho_U\). The negative letter is orthogonally conjugate.
Define
\[
 a=\frac{\kappa_1}{\kappa_0},\qquad
 \lambda=\frac{\kappa_2}{\kappa_1},\qquad
 \alpha=\frac{\log a}{\log\lambda},\qquad
 L=\log_\lambda\delta,\qquad N=\lfloor L\rfloor .
\]
Here \(a\) is near \(1/2\), \(\lambda\) near \(1/8\),
and \(0<\alpha<1/2\) is near \(1/3\).
Let \(R(q)\) be the initial constant run length in the reversed
history, zero for the empty history and infinite for the two
infinite constant histories.

## 1. Statements

**Theorem A.** Uniformly over histories, including those chosen
as a function of \(\delta\),
\[
                 G_q(\delta)\asymp
                    \delta\,a^{(N-R(q))_+}.                     \tag{PB1}
\]
The signed root gap itself gives the leading equivalent \(A\delta\)
for the two infinite constant histories, for some \(A>0\).
For every other fixed history, including the empty chart, there
is a positive, nonconstant continuous one-periodic function \(P_q\)
such that
\[
       G_q(\delta)=\delta^{1+\alpha}\big(P_q(L)+o(1)\big).        \tag{PB2}
\]

More strongly, for such a fixed history and every \(c>0\), all
gaps of length at least \(c\delta^{1+\alpha}\), once \(\delta\)
is sufficiently small, are the entire signed gaps at constant
input words \(s^n\), \(s=\pm\), \(n=N+O_{c,q}(1)\).
In particular on every fixed compact subinterval of \((0,1)\)
the largest true gap is \(o(\delta^{1+\alpha})\).
The last assertion is a statement about actual gaps after overlap.
Interior **formal** gaps of order \(\delta^{1+\alpha}\) do occur.

Two mechanisms give the exponents. The sign of a near-extreme
gap is controlled by the second-to-first projective rate \(\lambda\).
The width costs the additional rate \(a\). A potential interior
gap on this scale must pass through two branches simultaneously.
The limiting endpoints might coincide, but the gap cannot survive
the resulting displacement comparison, even at such an exceptional
coincidence.

**Theorem B.** Sample histories with the width-equilibrium law at
the upper threshold and put \(S_U=S(\rho_U)>1\). For each \(p>0\)
\[
    \mathbb E G_q(\delta)^p
      \asymp \delta^{p+\alpha\min(p,S_U)}
        \begin{cases}1,&p\ne S_U,\\
                     \log(1/\delta),&p=S_U.\end{cases}          \tag{PB3}
\]
The same holds if the equilibrium law is sampled at \(\rho_U-\delta\).
For the actual stationary sign histories, either at the threshold
or at the moving parameter, replace \(S_U\) by
\(p_0=\log(\kappa_0/2)/\log a<1\). Thus even the **ordinary mean**
under the actual sign law has a different exponent from the
typical-history gap, whereas the ordinary mean under the equilibrium
law has the typical exponent.

## 2. Constant-word estimates

Use a subscript \(\rho\) on spectral quantities when evaluated at
the moving parameter. The operators \(M_s\) are compact positive
self-adjoint because \(1+s\epsilon f>0\), with three isolated simple
leading eigenvalues by perturbation of the heat diagonal.
They depend analytically on \(\rho\), as do their first three
spectral projections, which can be obtained by integrating the
resolvent over fixed small disjoint circles. Norm errors after
projection onto the first few eigenvectors are bounded by the next
eigenvalue to the corresponding power. In particular
\[
       a_\rho^N\asymp\delta^\alpha,\qquad
       \lambda_\rho^N\asymp\delta,\qquad
       a_\rho^N/a^N,\ \lambda_\rho^N/\lambda^N\longrightarrow1.    \tag{PB4}
\]
The relative errors are \(O(\delta N)\).

Write \(W_w(q)\) for a hull width and \(g_p\) for the signed relative
gap of the chart with history \(p\), positive for separation.
The following three estimates will be used.

**Widths and positions.** Uniformly,
\[
        W_{s^n}(q)=(C_{s,q}(\rho)+o(1))a_\rho^n,\qquad
                            C_{s,q}(\rho)\asymp1.               \tag{PB5}
\]
Moreover for any fixed finite word \(u\) and fixed tail \(z\),
\[
 \begin{split}
  T_q(us^n z)
       &=E_{u,s}(\rho)+
        \frac{A_{u,s,z}(\rho)\,a_\rho^n}
             {1+B_{u,s,z}(\rho)\,a_\rho^n}
                    +O((a_\rho\lambda_\rho)^n),\\
  E_{u,s}(\rho)&=T_q(us^\infty).
 \end{split}                                                     \tag{PB6}
\]
All coefficients here may depend on \(q\) and are analytic near
the threshold. To see (PB6), evaluate the two linear rows of the
projective chart on \(M_u M_s^n V_1(z)\), using the symmetric
coordinates of [bridges §4](bridges.md).

The chart includes an increasing fractional linear correction,
which is absorbed into the two rows. After division by
\(\kappa_0(\rho)^n\), both numerator and denominator are affine
in \(a_\rho^n\) with error \(O((\kappa_2(\rho)/\kappa_0(\rho))^n)\).
The limiting denominator is nonzero by the cone normalization.
This gives (PB6). Uniform differentiability of rows for infinite
histories follows from the uniformly contracting analytic chart
recursions. Taking \(u\) empty and the two exterior tails gives
(PB5), where the strictly positive uniform leading coefficient is
also forced by the width comparison with
\(N_2(s^n)/N_1(s^n)^2\asymp a_\rho^n\) of [bridges §6](bridges.md).

**Relative gaps.** For \(u\) empty or starting in \(-s\),
\[
   g_{s^m u}(\rho_U)=-B_s(u)\lambda^m(1+o(1)),\qquad
                         B_s(u)\asymp1                          \tag{PB7}
\]
as \(m\to\infty\), uniformly in such \(u\). The constants may
depend on the fixed positive strength. At the moving parameter,
for any fixed \(q\), including \(q\) beginning in \(s\),
\[
    g_{s^n q}(\rho_U-\delta)
         = A\delta - B_{s,q}\lambda^n
                        +o(\delta+\lambda^n),                    \tag{PB8}
\]
as \(n\to\infty\), \(\delta\to0\).
Here \(A=-\partial_\rho g_{s^\infty}(\rho_U)>0\) is independent
of sign by reflection, and
\(B_{s,q}=B_s(u)\lambda^j\) if \(q=s^j u\) with the above convention,
or zero if \(q=s^\infty\).

To prove (PB7), first use the corrected chart \(G\) in
[bridges §4](bridges.md). Its gap is the smooth difference at the
inner endpoint tails as a function of the normalized plane \(V_2\).

At the threshold this difference vanishes at \(V_2(s^\infty)\).
The leading eigenvalues of \(\wedge^2 M_s\) are
\(\kappa_0\kappa_1,\kappa_0\kappa_2\), with a strict gap below
the second. Thus
\(V_2(s^m u)-V_2(s^\infty)\) is \(\lambda^m\) times a bounded
vector depending on \(u\), plus \(o(\lambda^m)\) uniformly.
The normalized denominator is bounded below by the leading
eigenvector pairing near \(E_2\). Taylor expansion gives the same
form for the corrected gap. Returning to the normalized scalar
chart only multiplies the gap by a positive secant factor which
converges uniformly to a fixed positive limit.

For the uniform lower bound on the magnitude, compare the pullback
covectors at the two histories based at the negative-side inner state.
Their second-coordinate difference has size
\(\asymp_\epsilon\lambda^m\) by [the wedge comparison in January §9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md)
or the constant-power calculation of \(D(s^m)\) in (B1)–(B5).
The change of base costs bounded factors as in
[January §4 of the pressure-boundary proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md).
The calculation also allows termination at \(u=\varnothing\):
the initial split between a sign and termination has transverse
size comparable to \(\epsilon\). By (T9) the third-coordinate
difference has magnitude at least \(\epsilon/2\) times the
second-coordinate difference. The inner-state difference has
zero second coordinate, nonzero third of order \(\epsilon^2\) and
tail of order \(O(\epsilon^4)\) by (T3). Thus its pairing changes
by at least \(c_\epsilon\lambda^m\). At \(s^\infty\) the pairing
was zero. The positive comparison in (T6) and strict upper-root
order give the stated negative sign and magnitude. This proves
(PB7). For \(m=0\) with \(u\) starting in \(-s\) the asymptotic
is not used.

Uniform convergence of the analytic gap derivatives at
\(s^m u\to s^\infty\) now gives (PB8). For all finite \(m\ge1\)
the strict upper-root comparison and compactness for the finitely
many short runs give, in addition,
\[
   -g_{s^m u}(\rho_U)\asymp_\epsilon\lambda^m,\qquad
          -\partial_\rho g_{s^m u}(\rho)\asymp_\epsilon 1
                       \quad\text{near }\rho_U.                 \tag{PB9}
\]
The derivative bound follows from differentiated (T2) and applies
also to the constant infinite histories. The empty parent has
strictly negative gap at the threshold.
All references to (T2), (T3), (T6), (T9) are to the
[transition formulas](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md).

## 3. Size and location of the gaps

A true gap has its entire length contained in some positive formal
gap. To see this follow its midpoint through any child hull containing
it. Eventually the width is too small to continue, since the
endpoints of every hull are realized. At the last parent the midpoint
lies in the open central gap. The two endpoints of that central gap
are also realized, proving containment. Importantly, if at any step
both children were available, both choices separately lead to such
a containing gap.

By (PB9), a positive formal gap has an initial identical run in
its reversed history of length at least \(N-C\), allowing an
infinite run. Its relative length is \(O(\delta)\). Conversely
a run of length at least \(N+C\) gives relative length
\(\gtrsim\delta\), after enlarging \(C\).
For any revealing word \(w\) in the preceding paragraph the final
identical input run therefore has length at least \(N-C-R(q)\)
when this is positive. Its hull width is at most a constant times
\(a^{(N-R(q))_+}\) by monotonicity of widths, (PB4)–(PB5) and
restriction. This proves the upper bound of (PB1).

Take \(s\) to extend \(q\)'s initial run, either sign if it is
empty, and take \(n=\max(0,N+C-R(q))\), with \(n=0\) for an
infinite run. The formal gap at \(s^n\) has the matching lower
size. It is a true gap. At each ancestor \(s^j\), \(j<n\),
its distance to the inner endpoint of the chosen child is at
least \(0.49^2 W_{s^j}(q)\). For \(n=j+1\) use the width of the
grandchild keeping that inner endpoint; for \(n>j+1\) use the
next exterior step. All ancestor overlaps are \(O(\epsilon^4)\)
in relative units and therefore miss this gap. This proves (PB1).
For a constant infinite \(q\), all positive relative gaps are at
most \((A+o(1))\delta\) by (PB9) and uniform convergence of
derivatives for the required long runs. The root attains this
leading term.

**Excluding interior alignments.** Fix \(q\) with finite \(R(q)\)
and \(c>0\). For a true gap of length at least
\(c\delta^{1+\alpha}\), every revealing word \(w\) has
\[
                      w=u s^n,\qquad n=N+O_{q,c}(1),\qquad
                              |u|=O_{q,c}(1),                    \tag{PB10}
\]
where \(u\) is empty or ends in \(-s\).
Indeed \(n\ge N-C-R(q)\), and the width of \(w\) is at least a
constant times \(\delta^\alpha\) but at most
\(C'0.51^{|u|}a_\rho^n\).

Suppose along a sequence \(\delta\downarrow0\) some revealing word
has nonempty \(u\). Pass to a subsequence fixing \(u,s\) and
\(n-N\). Write \(u=v(-s)\). At the split after \(v\), the point
\(T_q(v(-s)s^\infty)\) is the inner endpoint of its child.
At the threshold this endpoint lies strictly inside the hull of the
other child, because \(\bar v q\) is not an infinite constant history.

By (PB6) the moving midpoint tends to this point. Thus at that
ancestor one can also choose the other child and obtain a second
revealing word satisfying (PB10). Pass again to fixed data
\(u_i,s_i,k_i=n_i-N\), \(i=1,2\). Their limiting **codes**
\(u_i s_i^\infty\) are distinct since they differ at the split.
The two containing formal gaps have widths \(O(\delta^{1+\alpha})\)
by (PB10). Hence their left endpoints differ by
\(O(\delta^{1+\alpha})\).

We show this last statement is impossible. For both left endpoints
use (PB6) with the corresponding fixed inner tail. Write
\(x=a_\rho^N\asymp\delta^\alpha\), absorbing the bounded shifts
\(k_i\) into new analytic coefficients \(A_i(\rho),B_i(\rho)\).
Since \((a_\rho\lambda_\rho)^N\asymp\delta^{1+\alpha}\),
the endpoints take the form
\[
              E_i(\rho)+\frac{A_i(\rho)x}{1+B_i(\rho)x}
                            +O(\delta^{1+\alpha}).
\]
At the threshold \(E_1=E_2\), or there is already a contradiction.
The two limiting codes split at a fixed depth. At their crossing
the relative velocity in \(\rho\) is strictly nonzero by
[(I14)](interior.md), applied after removing their common prefix.
The derivative of the parent width multiplies a zero difference
there. Thus \(E_1(\rho)-E_2(\rho)\) is asymptotic to a nonzero
constant times \(\delta\).

In the two fractions replace \(A_i,B_i\) by their threshold
values with error \(O(\delta x)\). If the resulting rational
functions differ, their difference has a nonzero leading term
of order \(x\) or \(x^2\), by subtraction with a common denominator.
Either dominates \(\delta\) since \(2\alpha<1\). If they coincide,
the displacement of order \(\delta\) remains. Both conclusions
contradict the required \(O(\delta^{1+\alpha})\) proximity.

This excludes every nonempty \(u\) in (PB10). The remaining
formal gaps are the genuine exterior gaps already verified, and
their hulls converge to the outer endpoints. This proves the
location assertion.

## 4. Oscillations and the stationary law

For \(R(q)<\infty\) use the preceding conclusion on a largest
gap, which exists by compactness and the length lower bound.
From (PB5) and (PB8), for every fixed integer \(k\), at
\(n=N+k\) the positive part of its length divided by
\(\delta^{1+\alpha}\) differs by \(o(1)\) from
\[
          C_{s,q}(\rho_U) a^{k-t}
                (A-B_{s,q}\lambda^{k-t})_+,\qquad t=L-N .
\]
Consequently in (PB2) we may take
\[
 P_q(t)=\max_{s=\pm,\ k\in\mathbb Z}
       C_{s,q}(\rho_U) a^{k-t}(A-B_{s,q}\lambda^{k-t})_+.         \tag{PB11}
\]
For \(0\le t\le1\) one large fixed \(k\) gives a uniform positive
lower bound. All sufficiently negative \(k\) give zero, and
sufficiently large positive \(k\) are uniformly smaller than the
lower bound. Thus the maximum reduces locally to a finite one;
the same bounded-offset reduction for the true gaps follows
from (PB10). Periodicity follows by shifting the integer index.
The maximum cannot be constant on an interval, because each
positive analytic piece is nonconstant and finitely many of
their constant level sets cannot cover an interval. This finishes
Theorem A.

For the Gibbs law at \(\rho_U\), the probability of an initial
constant run of length at least \(j\ge1\) is comparable to
\(a^{S_U j}\) by (PB5) and Gibbs comparison. The probability of
exact length \(j\) has the same order by the uniform conditional
probability of the opposite sign. The moving Gibbs law has the same
bounds through \(j=N\), since \(S(\rho)\) is analytic there and
\(\delta N\to0\). For the sign law use
\(2^{-j}\langle e_0,M_s^j e_0\rangle\asymp(\kappa_0(\rho)/2)^j\).

Denote the appropriate exponent for the run tail by \(d\), either
\(S_U\) or \(p_0\). Therefore (PB1) gives
\[
   \delta^{-p}\mathbb E G_q(\delta)^p
         \asymp a^{dN}+\sum_{j=1}^{N-1}a^{dj+p(N-j)} .
\]
The sum is geometric unless \(p=d\), when every term equals \(a^{dN}\).
Use (PB4) to get (PB3).

For the strict inequality \(p_0<1\), the diagonal perturbation of
the symmetric letter at the threshold gives
\[
 \kappa_0=1+\epsilon^2+O(\epsilon^4),\qquad
 \kappa_1=\tfrac12+\epsilon^2(\tfrac12-1+1/28)+O(\epsilon^4).
\]
Indeed at zero the squared coupling between modes zero and one
equals \(1/2\), and that between one and two equals \(1/64\).
Divide by the corresponding signed diagonal differences in
second-order perturbation theory. The additional \(1/2\) in
\(\kappa_1\) comes from the heat parameter itself.
Odd terms vanish by sign conjugacy at fixed \(r\).
It follows that \(a<1/2<\kappa_0/2\), as needed.

## 5. Interior gap suppression gains a power for typical histories

For either fixed stationary history law of Theorem B at the upper
threshold there is \(\beta>0\) such that for almost every \(q\),
on **every** compact subinterval of \((0,1)\), the largest true gap
is \(O_q(\delta^{1+\alpha+\beta})\). The threshold on \(\delta\)
may depend on the compact interval. The same proof applies to
any fixed history law whose cylinder masses satisfy
\(\Pr([w])\le C b^{|w|}\) with \(b<1\).

We first give a uniform small-ball estimate at \(\rho_U\). There
are \(c_0\in(0,1)\), \(d>0\) and \(C<\infty\) such that for two
distinct tails \(x,y\) splitting after \(h\) common signs and
any \(t>0\),
\[
        \Pr_q\{|T_q(x)-T_q(y)|\le t\}
                           \le C(t c_0^{-h})^d.                 \tag{PB12}
\]
Remove the common prefix \(w\). The small-difference condition
requires the corrected difference \(\Phi(Z_{\bar w q})\) of
[bridges §4](bridges.md) for opposite first signs to lie in
\([-C t 0.49^{-h}, C t 0.49^{-h}]\).
When this bound is above a small fixed constant depending on
strength, take the trivial estimate by decreasing \(c_0\).

For two histories \(q,q'\) in this event agreeing for \(j\)
symbols before a split, and \(h+j\) sufficiently large, the
two corrected differences differ by at least
\(c_\epsilon(0.11)^{h+j}\). Here is a direct verification.
Write \(v\) for the common reversed word of length \(h+j\),
including \(\bar w\). Its corrected difference is below
\(\epsilon^4\) in magnitude by exponential chart convergence,
taking the initial small bound sufficiently small.
By (B5) the two plane coordinates are separated, in direction
\(h_v\) to vanishing relative error, by a magnitude comparable
to \(D(v)\). Indeed their tail quotients in (B5) are separated
by \(\gtrsim_\epsilon1\) by the opposite-sign cone proof of §3
there, while the compressed transverse operator has rank-one
error tending to zero.

Taylor expansion and (B8) give the stated lower bound.
First partition histories into a fixed finite number of cylinders
ensuring \(h+j\) large. Within each, any two members of the event
must then satisfy
\[
          (0.11)^j\le C_\epsilon t(0.49\cdot0.11)^{-h}.
\]
They belong to one common history cylinder at that scale. The
cylinder mass estimate proves (PB12), for instance with
\(c_0=0.49\cdot0.11\) and \(d=\log b/\log 0.11\).

Choose \(\eta>0\) small. The tails of the form \(u s^\infty\)
with \(|u|\le\eta N\) number \(O(2^{\eta N})\), and any two
distinct ones split by depth \(\lfloor\eta N\rfloor\).
By (PB12) the probability that two have values at distance at most
\(a^{N/2}\) is bounded by
\[
                C\left(2^{2\eta}a^{d/2}c_0^{-d\eta}\right)^N.
\]
Take \(\eta\) small enough for summability and also
\(\lambda^\eta>a\). Almost surely all these separations hold
eventually at \(\rho_U\), and \(R(q)<\infty\).

Suppose now that a true gap has length at least
\(\delta^{1+\alpha+\beta}\). The proof of (PB10) bounds
the prefix before the final run by
\[
            |u|\le \frac{\beta\log(1/\delta)}{\log(1/0.51)}
                          +O_q(1),
       \qquad n\ge N-O_q(1).
\]
Choose \(\beta>0\) small so that \(|u|\le\eta N\).
For nonempty \(u=v(-s)\), the ancestor after \(v\) has normalized
overlap at least \(c_q\lambda^{\eta N}\) by (PB9), since the
initial identical run of \(\bar v q\) has length at most
\(\eta N+R(q)\). An empty ancestor history has fixed strict overlap
as well. In that normalized chart the midpoint is
\(O_q(a^N)\) from the inner endpoint, much smaller than the overlap.

There is again a second revealing word. Each of the corresponding
eventually constant codes has scalar value within \(O_q(a^N)\) of
the midpoint at the moving parameter by (PB5) and bounded distortion,
and changing to the threshold costs \(O_\epsilon(\delta)\)
uniformly in codes. This contradicts the eventual separation by
\(a^{N/2}\). Only exterior constant words remain, proving the result.
This estimate uses a fixed typical history as the parameter moves;
one does not claim a single exceptional set covering every probability
law on histories.

## 6. The support regularity has two distinct thresholds

For any compact chart \(K=K_q\subset[0,1]\) let
\[
       d_G(K)=\inf\left\{d>0:\ \sum_{g}|g|^d<\infty\right\},
\]
where \(g\) ranges over the genuine gaps. This is zero for an interval.
Equivalently it is the limsup of
\(\log(1+\#\{g:|g|\ge t\})/\log(1/t)\) by dyadic summation.

**Theorem C.** Throughout the sufficiently weak window, uniformly
over all chart choices at each fixed parameter,
\[
 \begin{array}{ll}
   S\le1: &d_G=S,\\
   S>1,\quad \rho<\rho_U:
                    &1-C\epsilon^4\le d_G\le 1-\kappa<1,\\
   \rho\ge\rho_U:   &d_G=0 .
 \end{array}                                                     \tag{PB13}
\]
Here \(C\) in the lower bound is absolute and \(\kappa>0\)
can depend on the parameter. When \(S>1\), for \(1\le p<\infty\)
and \(0<s<1\), the exact criterion for the indicator on the whole
real line is
\[
  1_K\in W^{s,p}
       \quad\Longleftrightarrow\quad
       sp<1\quad\text{and}\quad\sum_g |g|^{1-sp}<\infty .          \tag{PB14}
\]
In particular the supremum of \(sp\) for positive Sobolev regularity
of the indicator jumps from at most \(C\epsilon^4\) on the disconnected
positive-pressure side to one at \(\rho_U\). This jump does not
require a decision as to interval components below the threshold.

**Proof.** For \(S\le1\), \(K\) has zero length, including equality
by [the January theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md).
For \(0<d<1\) the integral
\(\int_0^1 t^{d-2}|K+[-t,t]|\,dt\) is finite exactly when
\(\sum_g |g|^d<\infty\), by the formula
\(2t+\sum_g\min(2t,|g|)\) for the parallel length.

The critical index of the integral is the upper box dimension,
by grouping dyadic scales and using monotonicity. Here that dimension
equals \(S\) by the [January dimension theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md)
and the matching stopped-cylinder upper count.

At \(S>1\) and \(\rho<\rho_U\), (I1) gives the upper bound in
(PB13). Every point of the protected bounded-run set of
[the uniform congestion proof §4](intervals.md) has in every
radius-\(t\) ball a genuine gap of length at least \(c_\rho t\),
for some positive constant at this parameter. Hence the set is
covered at scale \(O(t)\) by the endpoints of gaps of length at
least \(c_\rho t\). Its dimension is at least \(1-C\epsilon^4\)
by [the original protected-route calculation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md).
This proves the lower bound without needing a uniform porosity
constant as \(\rho\) approaches \(\rho_U\). The connected regime
is immediate from the interval theorem.

For (PB14) integrate the kernel of the fractional seminorm first
over \(x\in K\), with \(y\notin K\) fixed. When
\(d=\operatorname{dist}(y,K)\le1\),
\[
                \int_K |x-y|^{-1-sp}dx\asymp d^{-sp}.
\]
The upper bound uses the full line beyond distance \(d\); the
lower uses the local length bound (FC7) at a nearest point of
\(K\). Integrating over the two exterior rays requires \(sp<1\)
near the endpoints, and the tails at infinity are harmless.
On a bounded gap the remaining integral then costs a constant
times \(|g|^{1-sp}\), proving (PB14).

## 7. A boundary test from protected microsets

Here we keep one fixed positive-pressure parameter. For each
sufficiently weak experiment one can take a large integer
\(k=k(\epsilon)\) tending to infinity as \(\epsilon\downarrow0\)
with the following property. If \(p\) is **any** infinite history
all of whose runs have length at most \(k\), then
\[
                      \dim_A(\partial K_q)\ge
                              \overline{\dim}_{B}\big(\partial K_p
                                         \cap(1/4,3/4)\big)
                              \qquad\text{for every }q.          \tag{PB15}
\]
In particular a single such \(p\) with empty interior forces full
Assouad dimension of the boundary of every chart, even if a typical
one were to have boundary of length zero. The central restriction
in (PB15) is used to avoid intrusion through the last few ancestors.

For the proof, choose \(k\) so that
\(C\epsilon^4<0.1(0.49)^{k+2}\), where \(C\) bounds the relative
overlaps. Set \(w_j=\overline{p|_j}\). In the coordinates of the
normalized restriction to \(w_j\), on the central open interval
\(J=(1/4,3/4)\), the blown-up whole support \(K_q\) agrees with
\(K_{\bar w_j q}\). Indeed every strict ancestor's other child
misses this central part. A split at that ancestor chooses a digit
\(s\); following the inner endpoint then needs repeated \(-s\).
If a second \(s\) is present, at most \(k\) opposite digits occur
before it and [the protected-route argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md)
gives relative distance at least \(0.49^{k+2}\) from the inner
endpoint. If no second \(s\) occurs, at most \(k\) opposite digits
remain, and the central quarter margin gives distance at least
\(0.49^{k+1}/4\) in units of the split hull. Thus no earlier
sibling can interfere on \(J\).

The charts \(T_{\bar w_j q}\) converge uniformly to \(T_p\).
Every point of \(\partial K_p\cap J\) is approximated by boundaries
of the normalized restrictions. Indeed approximate it by a support
point using the same code and choose an arbitrarily close exterior
point within \(J\), which remains exterior eventually by Hausdorff
convergence. The segment between the two points meets the boundary.
By the preceding separation these approximating boundaries are actual
boundaries of the rescaled \(K_q\). For each finite \(r\)-separated
subset of \(\partial K_p\cap J\), choose \(j\) so large that the
same number of points occurs at separation at least
\(r W_{w_j}(q)/2\) in a single interval of length \(W_{w_j}(q)\)
on \(\partial K_q\). The definition of Assouad dimension proves
(PB15). If the interior is empty, the central support has positive
length by (FC7), since even the first split has endpoints near
the midpoint. Thus the asserted bound is one.

The converse test also has a uniform form. If
\(\dim_A(\partial K_q)<1\) for any one chart, every bounded-run
history as above has an interval of **uniformly positive** size in
its central half. Indeed the same packing comparison bounds the
number of \(r\)-separated central boundary points by \(C r^{-d}\)
for one \(d<1\), uniformly in all such histories. Their
\(r\)-neighborhoods cover length at most \(C' r^{1-d}\). The
support in the middle third has a positive uniform lower length
by the same argument with (FC7). Choosing \(r\) small leaves a
support point in that third at distance at least \(r\) from every
boundary point, giving the interval. In particular this applies to
all alternating periodic histories.

The results identify a genuine regularity transition and the
log-periodic exterior scales. They leave open which stationary
[category alternative](interior.md) holds below \(\rho_U\).
Eliminating gaps of order \(\delta^{1+\alpha}\) on compact interior
windows, even with the additional power in §5, does not eliminate
smaller gaps there. And when boundary and support differ, the
Assouad bound of §7 concerns the boundary rather than the
Lebesgue-typical fiber.
