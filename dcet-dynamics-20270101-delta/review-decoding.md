# Reading near the full horizon and at fixed fractions

At precision \(e^{-\chi N}\) **giving up any sublinear number of signs
still gives success tending to zero**, at every critical strength and
in every initial chart. In the stationary ensemble the optimal error at
any fixed positive linear rate stays bounded away from zero at **every**
sufficiently fine resolution. The key is to compare an unknown density
correction with earlier samples of the same correction at a common
coarser precision. A rank comparison suffices without estimating its size.

## 1. One statistic and two inequalities

Use the hypotheses and notation of [decoding](decoding.md).
The input is \(\nu\) with initial chart \(q\) arbitrary, or chart and
input together are stationary \(\lambda(dp)\nu_p(dz)\), \(q=p\).
Write \(\mu\) for the input law given the starting chart. Set
\[
 R_j=S_jU,\quad U=\psi-\phi,\quad s_j=L+\log W_j,\quad
 A_j=\mu\{x:x|_j=Z_j,\ |T_q(x)-T_q(z)|\le e^{-L}\}.
\]
In both experiments the tail law given the starting chart and \(Z_j\)
is uniformly comparable to \(\nu\), and
\(\log(\mu[Z_j]/W_j)=R_j+O(1)\).

For a comparison precision \(r\to\infty\), put \(m=\lceil Cr\rceil\)
with \(C\) fixed large. At deterministic positions \(j\ge m\) use
only the block \(z_{j-m},\ldots,z_{j+m-1}\). Pad its reversed left half
to an infinite history \(p'\), and its right half to an infinite future
\(z'\), with fixed padding. Define
\[
 D_j(r)=r+\log\nu\{x:|T_{p'}(x)-T_{p'}(z')|\le e^{-r}\}.
\]
These statistics have the same one-point law at every such position
under either experiment. They do not depend on the initial chart.
Exponential chart forgetting and cylinder shrinkage allow \(C\) such
that both errors in chart and center are \(< e^{-r}/10\).
Thus the test defining \(D_j\) lies between actual restricted chart
balls about the true tail of radii \(e^{-r}/2\) and \(2e^{-r}\).

For any fixed finite list of deterministic positions the following
implications hold outside probability \(o(1)\) as \(L,r\to\infty\),
uniformly over starting charts in the first experiment:
\[
 \begin{array}{ll}
 s_j\ge r:&\log(A_j/e^{-L})\ge R_j+D_j(r)-O(\log L),\\
 s_j\le r:&\log(A_j/e^{-L})\le R_j+D_j(r)-(-s_j)_++O(\log L).
 \end{array}                                                     \tag{12}
\]
Indeed, if \(y\) is sampled from any probability \(\rho\) on \([0,1]\)
and \(0<u\le v\le2\), then except with probability \(O(L^{-3})\)
\[
    \rho(B(y,u))/u\ge L^{-3}\rho(B(y,v))/v .
\]
Partition by mesh \(u\). Each bad sampled cell has mass at most
\(L^{-3}u/v\) times that of its \(O(v/u)\) neighbors taken together.
Sum over cells. Apply conditioned on the actual history and prefix,
so \(s_j\) is known, comparing radii in the required order.
When \(s_j<0\) the restricted ball has full mass and
\(D_j(r)\ge-O(\log L)\) with high probability by comparison with radius
one. This proves (12).

Let \(P_{L,k}\) be the sampled length-\(k\) word posterior from a grid
of mesh \(e^{-L}\), given also the starting chart.
The numerator is at most \(A_k\). Except with probability \(O(L^{-3})\)
the denominator is at least \(L^{-3} A_0\) by summing neighboring cells.
Hence for any \(j\le k\)
\[
 -\log P_{L,k}\ge\log(A_j/A_k)-O(\log L).                          \tag{13}
\]

We use asymptotic independence for any fixed number of disjoint blocks
with gaps tending to infinity, uniformly even in block lengths.
The normalized transfer operator of the Hölder Gibbs law has the spectral
gap in [January §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
For a word \(w\) of length \(l\) the function
\(\mathcal L^l1_{[w]}(x)=\exp S_l\psi(wx)\) in normalized coordinates
has Hölder norm \(O(\nu[w])\) by summing geometric variations.
Apply the gap across the intervening \(g\) positions. For each word in
the first block and any event in the remaining future, joint mass is the
product up to relative error \(O(\theta^g)\), \(\theta<1\).
Iteration gives the claim for arbitrary events of the whole list by
summing these estimates over words.

## 2. Every sublinear retreat from the horizon

Let \(L=\chi N\), \(k=N+o(N)\). In either experiment, uniformly in
the arbitrary initial chart and grid offset in the first case, for
each \(\eta>0\)
\[
 \Pr\left\{-\log P_{L,k}<
       \max_{0\le j\le k}R_j-R_k+(-s_k)_+-\eta\sqrt N\right\}
                     \longrightarrow 0 .                         \tag{14}
\]
Thus [decoding (6)](decoding.md) extends with the bare Brownian
drawdown \(v|G|\) as a lower tail bound for all \(k=N+o(N)\).
Optimal success tends to zero, including on each fixed positive-mass
restriction, and
\(\liminf H(Z_k\mid\text{grid, chart})/\sqrt N\ge v\sqrt{2/\pi}\).
In the square-root window (14) retains the original extra term.

**Proof.** Choose \(r=o(N)\) with \(r/(|N-k|+\sqrt N)\to\infty\).
Then \(s_k\le r\) with high probability. Near each of finitely many
distinct macroscopic times \(Nt_i\), \(1\le i\le H,\ 0<t_i<1\),
place \(M\) positions \(\lfloor Nt_i\rfloor+3lm\), \(1\le l\le M\).
Their \(s_j\)'s exceed \(r\) with high probability by the width law.
These blocks and the block at \(k\) are disjoint with diverging gaps
for fixed \(H,M\). In one group the probability that all its \(D_j(r)\)
are strictly below \(D_k(r)\) is at most \(1/(M+1)+o(1)\) by comparison
with independent identically distributed samples. Ties cause no problem.
No independence from the path \(R\) is needed. Except with probability
at most \(H/(M+1)+o(1)\), use (12) and (13) at a representative in
each group with \(D_j(r)\ge D_k(r)\).

By the functional central limit theorem, oscillations of \(R/\sqrt N\)
within these fixed groups tend to zero in probability. A sufficiently
fine fixed mesh in \((0,1)\) approximates its full maximum within
\(\eta/2\) outside arbitrarily small probability, including both ends
by tightness and \(k/N\to1\). Choose this mesh first, then \(M\) large,
then let \(N\to\infty\). This proves (14). Success and entropy follow
as in [decoding §2](decoding.md) by strict positivity almost surely of
the Brownian drawdown.

## 3. A fixed fraction in every chart

There exist \(\theta\in(0,1)\) and \(b,c>0\) such that for
\(L=\chi N,\ k=\lfloor(1-\theta)N\rfloor\), at all sufficiently
large \(N\), in either experiment,
\[
       \Pr\{\log(A_0/A_k)\ge b\sqrt N\}\ge c.                    \tag{15}
\]
The constants are uniform over arbitrary initial charts in the first
experiment. Thus every \(k'\ge k\) has optimal error bounded below,
by (13). In fact the lower bound on error can be made arbitrarily
close to one by taking \(\theta\) sufficiently small. Otherwise a
diagonal sequence \(\theta_i\downarrow0,\ N_i\to\infty\) contradicts
(14).

For (15) choose \(b>0\) small and \(c>0\) such that with probability
\(>3c\) the limiting Brownian path at \(1/2\) exceeds its terminal
value by \(4b\). By continuity choose \(\delta\in(0,1/8)\) so the
event that the infimum on \([1/2,1/2+\delta]\) exceeds the supremum
on \([1-\delta,1]\) by \(3b\) has probability \(>2c\). By weak
convergence the rescaled \(R\) path has this property with probability
at least \(2c\) for large \(N\). Choose \(M\) with \(1/(M+1)<c/2\).
Put \(r=2\chi\theta N\) and take \(\theta<\delta\) sufficiently small
to place \(M\) positions as in §2 near \(N/2\), all in the indicated
first interval, with all blocks separated by at least \(m\) from
one another and from the terminal block at \(k\). Then \(s_k<r\)
and \(s_j>r\) for all earlier comparison positions with high probability.
The same rank bound gives at least one \(D_j(r)\ge D_k(r)\) except
with probability \(<c\) by a fixed margin. On intersection with
the path event apply (12) and \(A_0\ge A_j\). This proves (15).

## 4. Every positive linear rate in the stationary ensemble

For every \(a>0\) there exist \(b_a,c_a>0\) such that at every
sufficiently large precision \(s\), for \(h=\lfloor as\rfloor\),
\[
 \Pr_{\lambda(dp)\nu_p(dz)}
        \{P_{s,h}\le e^{-b_a\sqrt s}\}\ge c_a .                    \tag{16}
\]
Any grid translation measurable in \(p,s\) is allowed. In particular
the optimal error has positive liminf and conditional entropy has
liminf at least \(c_ab_a\) after division by \(\sqrt s\).
This removes the log-scale average from [decoding (11)](decoding.md).

**Proof.** Apply (15) in the stationary experiment with
\(N=3s/(\chi\theta)\). Then \(s_k=3s+o_{\Pr}(s)\), so all \(s_j\)
through \(k\) exceed \(s\) with high probability. Partition
\([0,k]\) at deterministic integer indices into \(B\) segments of
positive lengths at most \(h\), where \(B\) is a constant independent
of \(s\) after increasing it if necessary. By telescoping (15), on
an event of probability at least \(c-o(1)\) some segment \([j,j']\)
satisfies
\[
                A_{j'}/A_j\le e^{-b\sqrt N/B}.
\]
Write \(d=b\sqrt{N/s}/B>0\). In the shifted chart at \(j\), with
tail law \(\nu_{p_j}\), this ratio is the posterior fraction in the
sampled ball of radius \(e^{-s_j}\) for the next \(j'-j\) signs by
[decoding (1)](decoding.md). Use a fine cell of mesh \(e^{-s_j}\)
in this normalized chart. Its posterior for the sampled block is at
most \(s^3 e^{-d\sqrt s}\) except on an event of probability
\(O(s^{-3})\), by the neighboring-cell test conditional on the past.
The mesh is known given the past at \(j\), since the two-sided shift
is invertible and the width is determined by the starting history
and prefix.

Now take the prescribed coarse grid at precision \(s\) for the
shifted chart. Each fine cell with \(s_j\ge s\) meets at most two
coarse cells using half-open conventions. In each of these list all
length-\(h\) words of coarse posterior above \(e^{-d\sqrt s/2}\),
truncated to length \(j'-j\). The combined list has at most
\(2e^{d\sqrt s/2}\) entries. Given past and fine cell the probability
of sampling a listed entry of fine posterior at most \(s^3e^{-d\sqrt s}\)
is at most \(2s^3e^{-d\sqrt s/2}\). Thus except on vanishing probability
the tiny segment posterior forces a sampled coarse posterior at most
\(e^{-d\sqrt s/2}\) for the requested \(h\) signs. Sum over the fixed
number of deterministic segments. Each shifted coarse test has exactly
the original law by stationarity. Hence (16) holds with \(b_a=d/2\)
and \(c_a=c/(2B)\). Optimal error is at least \(c_a-o(1)\) since
the conditional chance of correctly guessing an entry of posterior
at most \(\eta\) is at most \(\eta\). The entropy bound is immediate.

## 5. Audit and scope

The proofs in [decoding §§1–3](decoding.md) check out relative to the
January inputs. In §1 the first comparison starts on the positive-mass
event itself, and the backward annulus test is only needed for later
visits. This is enough since the conditional central limit theorem on
that fixed event retains a strictly positive Gaussian tail. The terminal
mass bound costs only a bounded number of residual digits after the
annulus cutoff is fixed. In §2 the random residual precision is known
on each prefix. Uniform probability control of the projected tail
therefore suffices and the undershoot penalty in (10) has the indicated
negative sign. In §3 the bounded density at width stopping times follows
from the positive minimum width cost on the invertible extension.
The fixed deterministic shifts used in (16) avoid that stopping step.

The comparison does not identify the exact arcsine curve at every
strength, or settle exact empty-chart inversion. Stationarity is used
essentially to bring the coarse posterior tests back from shifted
histories in §4. The all-exponent obstruction for a single prescribed
chart also remains open here.
