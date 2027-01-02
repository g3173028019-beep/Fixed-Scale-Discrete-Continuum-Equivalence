# Ordinary high-density tails at a deterministic chart

Work at any sufficiently weak **fixed positive critical** strength.
Use [F §§14–27](fourier.md), the absolute all-chart success theorem
[(CC1)](check-contact.md), and the log-mass path
\(R_n(p,x)=\log(\nu[x|_n]/W_{x|_n}(p))\).
The normalization in F is
\[
     \kappa=v^{-1}\sqrt{2\chi/(\pi\log 2)},\qquad
     \mu_p=(T_p)_*\nu .
\]

**Theorem DT.** The nonaveraged limit is
\[
   \lim_{t\to\infty} t\int_{\{f_p>t\}}\Phi(y)\,dy
                        =\kappa\int\Phi\,d\mu_p                 \tag{DT1}
\]
for every continuous test, uniformly in finite and infinite
initial histories, including the empty chart. Here \(f_p\)
is the limiting square-root normalized density in (F47).
Thus normalized upper-tail length recovers the original singular
probability without any averaging of histories or clipping in
height.

Section 5 gives the higher-dimensional product law and sharp
counterexamples for rough volume changes. Sections 6–7 determine
what happens to the histories on those peaks. Independent
posterior draws have a common Brownian path through its first
hit of height one and independent radial continuations thereafter.
The common microscopic prefix length divided by the square of
the logarithmic height converges to the hitting time.

The proof uses a cut close to the top in **cost**, at a
macroscopic distance in **symbol time** from the initial history.
Three ingredients have different purposes. The all-chart
arcsine result separates the high tail among the cut prefixes.
A late occupation bound makes clipped tail increments insensitive
to the remote history when the remaining cost is small compared
with the square root of the number of common digits.
An earlier free word then smooths the cost argument of a bounded
function, even with the whole remaining suffix specified.
All three steps take place at this fixed strength.

## 1. Sampling near a high level identifies an earlier prefix

Put
\[
  Q_{u,h}(s)=\min(s,e^{u+h})-\min(s,e^u),\qquad h>0.
\]
Use the reference measure \(\Gamma_p^\infty\) of (F68)
and its posterior \(\Pi_{p,y}\).
In fact \(\Gamma_p^\infty\) is independent of \(p\).
All the costs \(R_i(p,\cdot)\) at two initial charts differ
by at most a common constant, simultaneously in \(i\), by the
minor comparison \(W_w(p)\asymp A(w)\). Thus the fixed-depth
survival construction (F49) sandwiches a hard measure in one
chart between hard measures in the other at levels shifted
by this constant. Increase both levels to infinity.
Write \(\Gamma^\infty\) for the common measure.

The following finite measure has mass bounded above and away from
zero uniformly as \(u\to\infty\):
\[
   \Theta_{p,u}(dy,dx)=
      e^u1_{\{f_p>e^u\}}\,dy\,\Pi_{p,y}(dx).
\]
It is the measure of (F83) before taking limits. Put
\(S_p(x)=\sup_iR_i(p,x)\). For each \(B\ge1\), \(u>B+2\),
\[
    \Theta_{p,u}\{|S_p-u|>B\}\le C e^{-cB}.                    \tag{DT2}
\]
Indeed above \(u+B\) use the first-crossing hulls, whose total
length is \(O(e^{-u-B})\). Below \(u-B\), dominate by
\(\Gamma_p^{u-B}\le\Lambda_p^{u-B}\), split the projected
density at \(e^{u-B/2}\), and apply (F52) and (F47).
This verifies the bound uniformly in the chart.

Take two independent posterior draws above the same \(y\) in
this measure. Up to cost \(2Ce^{-cB}\) both maxima lie in
\([u-B,u+B]\). Restrict to this event. On each side stop
at the first index \(\tau\) with \(R_\tau>u-B-1\) and then
replace the rest by an ordinary \(\nu\)-continuation given that
prefix. The changed marginals are bounded by \(C(1+B)\nu\),
uniformly in \(u,p\). Indeed the original mass is dominated by
\(\Gamma_p^{u+B}\); on a first-hit word \(w\) the latter has
mass at most \(C(1+u+B-R_w)\nu[w]\) when it survives the
upper barrier, by (F49) or (F74). The same bound applies to
a submeasure of either marginal. This proves the claim by
summing over the prefix-free stopping family. The two changed
outputs are within their respective stopping widths of the
common \(y\).

Fix \(0<\delta<1/8\), a lower time \(r>0\), an upper time
\(T>r\), and a finite ordered grid of deterministic times
\(r\le s_1<\dots<s_m\le T\). Test at depths
\(n_i=\lfloor s_i u^2\rfloor\), and accept the first word
for which
\[
  1-2\delta < R_{n_i}/u <1-\delta,\qquad
       \max_{j\le n_i}R_j/u<1-\delta/2 .                        \tag{DT3}
\]
Write \(\mathcal A\) for this prefix-free family. The other
inputs are left unassigned. Let \(e\) be the probability that
the corresponding tests on the path \(vB\) with unit height
fail at every grid point. The ordinary sign probability of
nonassignment tends to \(e\), uniformly in \(p\), by bounded
distortion and the invariance principle. The grid can be chosen
so \(e\) is arbitrarily small: first take \(r\) small and \(T\)
large and then a fine grid at this fixed \(\delta\). Almost
surely the continuous path passes through the open band in
(DT3) before first hitting \(1-\delta/2\).

On the pair measure just described the mass of either draw
unassigned is at most
\[
                      C e^{-cB}+C(1+B)(e+o(1)).                \tag{DT4}
\]
Indeed for fixed \(B\) the assignment decision is made by
the stopping time used in the replacement: at and after that
time the earlier-maximum test can never pass. Thus the marginal
domination applies, and the exceptional tails have (DT2).
On the same pair measure, the mass with both assigned but
assigned to **different** words tends to zero.

Here are details of this last assertion. First keep \(B\)
fixed and restrict to the good height band. For each changed
path, its scaled log-cost process at times \(j/u^2\) and
its scaled stop \(\tau/u^2\) are tight, including on the entire
positive time line with the compact-open path topology.
Each marginal subsequential limit as a finite measure is
dominated by \(C(1+B)\) times the Brownian law with its
first passage of level one. This follows from the domination
above and the continuity of first passage at almost every
Brownian path, since the level tends to one and Brownian
motion immediately crosses the level. Use integer horizons
\(\lfloor u^2\rfloor\) equivalently. Width costs scale to
\(\chi\) times time, uniformly over compact time windows.

In a joint limit the two running maxima agree up to the
earlier stop. Indeed at any rational time strictly before
both stops, the changed outputs are exponentially closer than
the mesh \(e^{-\chi u^2 s}\) at that time. More precisely
work first on stops beyond \(s+\xi\) for fixed \(\xi>0\);
by the width law the displacement is bounded by
\(2e^{-\chi u^2(s+\xi/2)}\) off a vanishing event. Choose a
uniform common grid translation at this mesh, independently
of the pair. The observed cells coincide with probability
tending to one there. By (F14) the sampled log densities
divided by \(u\) have the respective running maxima as limits.
All errors transfer by marginal domination uniformly in the
translation. Countably many times, vanishing margins and
continuity give the assertion. The stops must then agree,
since both maxima have reached one at the earlier stop.

For a deterministic grid depth \(n_i\) satisfying (DT3)
in the limit, there is a rational \(s>s_i\) before the common
stop with running maximum at \(s\) strictly higher than the
one at \(s_i\). The finite grid tests have null boundaries by
the continuous Brownian laws. At that rational later time both
paths have their maxima strictly after \(s_i\). At its cell
mesh the ordinary sampled posterior probability for the true
\(n_i\)-word tends to one on this event, by (CC1) for each
marginal, regardless of their coupling. More explicitly use
the two tests that the ordinary posterior exceeds \(1/2\),
and discard the event of different measured cells as above.
The former tests hold in the limit on the indicated event by
domination and the joint path version of (CC1). In the same
cell two distinct words cannot both pass. This proves agreement
through any accepted depth on either path, by a countable
union over the witnessing rational times and positive margins.
The tests are deterministic on those prefixes, so their first
assignments also agree. Finally send \(B\to\infty\) to remove
the original pair restriction. This proves the assertion
uniformly, since the same argument applies to any sequence
of prescribed charts.

### Adding the clipped increments, rather than the full clips

Write \(F_{p,w}\,dy=(T_p)_*(1_{[w]}\Gamma^\infty)\).
By (F69)–(F70), these are
\[
  F_{p,w}(y)=e^{R_w}
     f_{\bar w p,g_w}\big((y-a_w)/W_w\big),
 \quad
  f_{p',g}=f_{p'}\int g\,d\Pi_{p',\cdot},
 \quad
  g_w(z)=\langle V_1(\bar w),V_1(z)\rangle .
\]
The notation \(f_{p',g}\) means the projection density for the
weighted infinite measure. In particular \(F_{p,w}/f_p\)
is the exact length posterior of the word. Include an
unassigned piece to obtain a partition of \(f_p\).

For fixed \(h>0\) the following estimate holds with \(B\)
large and fixed, and then \(u\to\infty\) at the fixed grid:
\[
 \limsup_{u\to\infty}\sup_p
 \int\left|Q_{u,h}(f_p)-\sum_{w\in\mathcal A}Q_{u,h}(F_{p,w})\right|dy
          \le C_h e^{-cB}+ C_h e^{B}(1+B)e .                   \tag{DT5}
\]
Constants can be enlarged and \(c>0\) decreased independently
of the grid and \(\delta\). The right side can be made arbitrarily
small.

On \(f_p\le e^u\) there is no contribution. At \(e^u<f_p\le
e^{u+B}\) write \(z=f_p(y)\), \(p_w=F_{p,w}/z\), and
\(p_*=\max_{w\in\mathcal A}p_w\), zero if none. The absolute
difference is bounded by \(2z(1-p_*)\), using the Lipschitz
bound one on the largest component and \(Q_{u,h}(x)\le x\)
on the rest. Since \(1-p_*\le 1-\sum_{\mathcal A}p_w^2\),
the integrated error is bounded by twice \(e^B\) times the
pair mass with no common accepted prefix. In this comparison
use (DT4) at **a larger band parameter** \(B'=C_0 B\) with
\(C_0\) sufficiently large to absorb \(e^B\) in the first
tail. This gives the required bound on this range.

The large values \(f_p>e^{u+B}\) require a separate estimate,
since the sum of the increments of many small components
need not be bounded by a single increment. The root increment
there costs \(O_h(e^{-B})\) by (F47). For each accepted \(w\),
use \(Q_{u,h}(F_{p,w})\,dy\) with the conditional law on its
own fiber. In the coordinates after \(w\), this is \(\nu[w]\)
times the analogous measure at log height \(u-R_w\) for the
weighted input \(g_w\Gamma^\infty\). Here
\(c\le g_w\le C\). Its mass outside the residual band
\[
         |S_{\bar w p}-(u-R_w)|\le B/3
\]
is \(O_h(\nu[w]e^{-cB})\) by (DT2): its density is bounded
by \(C_h e^{u-R_w}\) on a tail at least a fixed positive
multiple of \(e^{u-R_w}\), and its conditional probabilities
are dominated by a constant times the original residual ones.
This applies because \(u-R_w\ge\delta u\). In the residual
band the full path satisfies \(S_p\le u+B/2\) for large
\(B\), by (DT3) and bounded conditional likelihoods.
Each increment is bounded by its component density and the
symbolic components are disjoint. Thus their summed mass on
the remaining high set is at most
\[
       \int_{\{f_p>e^{u+B}\}} f_p^{\,u+B/2}\,dy
                  \le C e^{-c B},
\]
using (F52) at threshold \(e^{u+3B/4}\) and (F47) below it.
This proves (DT5).

For an infinite history \(p'\) write
\(\mathfrak f_{p'}=f_{p',g_{p'}}\) with
\(g_{p'}(z)=\langle V_1(p'),V_1(z)\rangle\), as in (F85).
Use the same definition for finite histories. Put
\[
   J_{p'}(x,h)=\int Q_{x,h}(\mathfrak f_{p'})\,dy .
\]
Then the integrals in the sum of (DT5) can be replaced by
\(\nu[w] J_{\bar w p}(u-R_w,h)\), at summed cost \(o(1)\).
Indeed the two likelihoods differ uniformly by \(O(0.51^{|w|})\)
and are bounded above and below. A relative perturbation of
a positive density by \(\eta\le1/2\) changes the integral of
\(Q_{x,h}\) by \(O_h(\eta)\) under the bound (F47): use its
Lipschitz constant on the range
\([e^x/2,2e^{x+h}]\) and constancy outside. Here
\(|w|\ge r u^2-O(1)\). The normalization follows from
\(e^{R_w}W_w=\nu[w]\).

## 2. Stability of a clipped increment under forgetting

For fixed \(h>0\) we claim
\[
 \lim_{\epsilon_0\downarrow0}\limsup_{m\to\infty}
 \sup_{\substack{p,p'\ \text{sharing }m\text{ digits}\\
                 1\le x\le\epsilon_0\sqrt m}}
             |J_p(x,h)-J_{p'}(x,h)|=0.                         \tag{DT6}
\]
A direct uniform approximation to the entire density at a
growing barrier would be unnecessarily strong. Only its clipped
increment must be approximated.

Fix a large constant \(B\), and set \(a=x+B\).
For a bounded nonnegative cylinder multiplier \(g\) of fixed
depth \(d\), write
\[
     \lambda^{a,g}_p=(T_p)_*\big(g\,G(S_p-a)\,\Gamma^\infty\big).
\]
By (F68) and the integral of the hard measures against
\(-G'(b-a)\,db\), this is exactly the smoothed surviving
measure of §15 with multiplier \(g\). Its density is denoted by
\(f^{a,g}_p\). Write \(P_j\) for a dyadic averaging operator
with an arbitrary common translation across all levels.
We need the following late energy bound, for \(j_0\) sufficiently
large and \(a\le 2\sqrt{j_0}\):
\[
 \sum_{j\ge j_0}\sum_{\substack{I\in\mathcal D_j\\
                     2^j\lambda(I)\ge e^{x-1}/2}}
           \frac{|\lambda(I^+)-\lambda(I^-)|^2}{\lambda(I)}
       \le C_{B,d}\left(\frac{1+a}{\sqrt{j_0}}+e^{-c j_0}\right),
                  \qquad \lambda=\lambda^{a,g}_p.              \tag{DT7}
\]
The multiplier has a fixed common supremum bound. We verify
the estimate separately because the threshold here is **below**
the barrier, unlike the large-surplus test in (F52).

First take the finite approximating measures
\(\sqrt{1+J}\,(T_p)_*(g\,g_J^a\nu)\) through levels
\(j_0\le j\le J/2\), with the hard linear penalty
\(b^0_n(t)=-2(t-n)_+\) used in F §15. At these levels the
terminal normalization divided by the residual survival
denominator is bounded by two. Keep a smooth excess test at
density at least \(e^{x-1}/4\), allowing a factor of two for
passing to the limit. Split the multiplier into its \(2^d\)
cylinders. At level \(j\) put \(H_i=2^i H_0\), starting with
\(H_0\) a sufficiently large constant depending on \(B\),
\(L_i=\lfloor\beta H_i\rfloor\), \(K_i=\lceil A L_i\rceil\)
and \(h_i=j-K_i-2\). Stop the list at the first \(H_i\)
exceeding \(C(1+j)\) with \(C\) large enough, as \(a\le
2\sqrt{j_0}\). Choose \(\beta\) small enough that \(K_i\le j/4\)
and the cost changes by at most \(H_i/6\) between
\(\tau_{h_i}\) and \(\tau_j\). These choices are possible
uniformly using bounded steps in both times.

As in (F53), assign paths in order of decreasing \(i\),
testing survival below \(a+1\) through \(\tau_{h_i}\) and
\[
     A_i\le a-R_{\tau_{h_i}}\le 2H_i,\qquad
                 A_0=-1,\qquad A_i=H_i/3\quad(i\ge1).
\]
Use \(E_{j,i}\) for the assigned event, restricted to the
given multiplier cylinder. The resulting events are decided
at their respective cuts and cover the paths of nonzero weight:
take the first dyadic height above \(a-R_{\tau_j}\) in the
increasing list and use the variation bound. All these cuts
are past depth \(d\). In Cauchy–Schwarz on the signed
differences use weights \(C_d(1+i)^2\). The contribution for
\(i=0\) is at most \(C_{H_0,d}\nu(E_{j,0})\) by conditional
survival (F25) with zero logarithmic penalty, since the tested
gap there is bounded. For \(i\ge1\), a cell is heavy for this
component when its **unweighted** triple-cell density is at
least \(e^{a-A_i}2^{40 K_i}\). Use the component's absolute
discrepancy on such cells, justified by its mass being at most
the full mass. Apply (F31) in its §15 version. On the remaining
cells (F32) bounds the ratio of component to full mass by
\[
                  C_d(1+K_i)^3 e^{B+1-A_i}2^{40K_i}
                              \le C_d'e^{-cH_i}
\]
on decreasing \(\beta\) and increasing \(H_0\).
Thus before the Cauchy–Schwarz weights the bound is
\[
 C_d\left(e^{-c H_i}\nu(E_{j,i})+
       \sum_{g'\ge K_i/6}e^{-c g'}
         \nu(P_{t_{g'}}(E_{j,i}))\right),
 \qquad t_{g'}=\max(0,j-K_i-2g'-C_6).                           \tag{DT8}
\]
The ancestor event \(P_{t_{g'}}(E)\) here has the meaning
of (AC13), unrelated to dyadic averaging.

For a fixed height class the cuts \(h_i\ge j/2\) run through
levels without repetition as \(j\) varies. For the ancestor
terms with \(t_{g'}\ge j_0/4\), the same holds at fixed \(i,g'\).
In either case the corresponding path must survive below
\(a+1\) and be within \(O(1+H_i+g')\) of that level.
Start (F54) at the earlier width cut \(\lfloor j_0/8\rfloor\).
The probability of surviving to it is \(O((1+a)/\sqrt{j_0})\)
by (F23), since at least a fixed multiple of \(j_0\) signs
have been used. Conditional on survival the expected number
of subsequent visits in that strip before crossing is at most
\(C(1+H_i+g')^2\) by the same stopped concave function in (F54),
uniform in the starting distance. A symbolic step accounts for
only boundedly many width levels. This bounds the sums over \(j\)
in (DT8), and also the \(i=0\) term with \(g'=0\). Finally
\(t_{g'}<j_0/4\) implies \(g'\ge c'j\) for sufficiently large
\(j\), so these terms cost exponentially little even by the
trivial probability bound. The two exponentials in (DT8)
absorb all polynomial factors in the layer sums, proving
the finite approximation to (DT7). At each fixed level the
cell masses converge by F §15 and its cylinder extension in §26.
The slack in the test threshold allows passage first through
any finite number of levels and then to their increasing
limit. This proves (DT7).

### Proof of (DT6)

Approximate \(Q_{0,h}\) within \(\eta\) by a smooth function
\(F\) vanishing on \([0,e^{-1}]\) and constant above \(e^{h+1}\),
with bounded first two derivatives. Write
\(F_x(z)=e^x F(e^{-x}z)\). The cost of smoothing the **full**
increment is \(O_h(\eta)\) in length integral by (F47), since
the densities differ only above threshold \(e^{x-1}\) in this
comparison. The same bound holds for cylinder multipliers
bounded above and below. For \(D\ge0,\ 0\le z\le D\),
\[
  \left|\tfrac12 F_x(D+z)+\tfrac12 F_x(D-z)-F_x(D)\right|
       \le C_{h,\eta}\,1_{\{D\ge e^{x-1}/2\}}z^2/D ,
\]
with zero cost at zero. For \(z\le D/2\) use
\(|F_x''(s)|\le C_{h,\eta}/s\) on positive values, and for
larger \(z\) use the Lipschitz bound. Therefore (DT7) and
dyadic telescoping give
\[
 \left|\int F_x(f_p^{a,g})-\int F_x(P_{j_0} f_p^{a,g})\right|
          \le C_{B,d,h,\eta}
                    \left((1+a)/\sqrt{j_0}+e^{-c j_0}\right).
\]
The limit in the telescoping step follows from \(L^1\)
differentiation and the Lipschitz property.

Take \(g=g_{p,d}\) equal to \(g_p\) at one fixed representative
of each depth-\(d\) cylinder. This changes the full increment
by \(O_h(0.51^d)\), by the relative comparison after (DT5).
The smoothed density test at the full measure and at the
barrier \(a=x+B\) differs in integral by \(O_h(e^{-B})\),
since the outputs omitted by the barrier all lie in first-hit
hulls of total length at most \(e^{-a}\) and the test is
bounded by \(C_h e^x\). No integrability of the full density
is required.

For two charts sharing \(m\) digits, the uniform difference
of their scalar maps is \(O(0.52^m)\). More importantly,
\[
       |R_i(p,z)-R_i(p',z)|\le C 0.52^m
                                  \quad\text{for all }i,z .
\]
Indeed the two histories before the next sign after \(j\)
digits share their first \(m+j\) digits. Apply geometric
forgetting at each child log width and sum. Thus the two
symbolic measures
\(g_{p,d} G(S_p-a)\Gamma^\infty\) and
\(g_{p',d}G(S_{p'}-a)\Gamma^\infty\)
differ by \(O((1+a)0.52^m)\) in total variation, by the
Lipschitz property of \(G\), the corresponding bound for
\(g_{p,d}\), and the \(O(1+a)\) mass under a barrier enlarged
by a constant. Use one common translated dyadic grid, uniformly
translated. Pushing the common part to the two scalar outputs
separates their level-\(j_0\) cells with probability at most
\(C 2^{j_0}0.52^m\). The expected \(L^1\) distance of the coarse
densities is thus \(O((1+a)2^{j_0}0.52^m)\).

Take \(j_0=\lfloor m/2\rfloor\). The preceding bounds, using
the coarse densities only after smoothing, give for the
difference in (DT6) the upper limit
\[
              C_h(\eta+0.51^d+e^{-B})+
                       C_{B,d,h,\eta}\epsilon_0 .
\]
First send \(\epsilon_0\) to zero with \(B,d,\eta\) fixed.
Then make the remaining errors arbitrarily small. This proves
(DT6). In particular accumulated symbolic depth of order
\(u^2\) suffices when the remaining height is \(o(u)\).

## 3. A free initial block smooths even after specifying the suffix

We use (F90) in the following form. Let \(w\) have length
\(n\ge m\to\infty\) under \(\nu\). Fix the suffix \(w_{m+1:n}\)
arbitrarily, and optionally the first \(d\) letters for any
fixed \(d\). For any fixed shift \(h\in\mathbb R\), uniformly
in these choices and in \(p\),
\[
 \sup_{\|F\|_\infty+\operatorname{Lip} F\le1}
 \left|\mathbb E\!\left[
    F(R_n(p,w)+h)-F(R_n(p,w))\mid\text{specified letters}
                          \right]\right|\to0.                  \tag{DT9}
\]
Here the cost uses the unconditional likelihood \(\nu[w]\)
even after the indicated conditioning. The suffix is allowed
to be much longer than \(m\).

To verify this version, put \(w=zv,\ |z|=m\).
The logarithmic minor representation before (F92) holds with
the same uniform endpoint error on fixing the first and last
\(j\) signs, including for finite histories. Replacing
\(\rho_p[w]\) there by \(\nu[w]\) just removes a bounded
term with exponentially small variation in the initial letters.
The cost after subtracting the deterministic \(R_{|v|}(p,v)\)
differs from \(R_m(p,z)\) by \(O(1)\) by bounded
concatenation errors. Thus under the specified laws, outside
vanishing probability this centered variable lies between
\(-2m^{0.6}\) and \(2m^{0.6}\), by Gibbs comparison and the
centered Hölder bound. A fixed initial cylinder costs a bounded
factor depending on \(d\).

For any fixed frequency band \([-T,T]\), put the blocks of
(F92) in the middle third of **the first \(m\) signs** with
buffers of length \(C_A\log m\). Each active block has a fixed
length depending on \(T\) and strength. The interval estimate
for \(3\log N_1-\log N_2\) holds with arbitrary fixed left
and right contexts by (F11) with first mixed coefficient three.
The small endpoint error is now \(O_\epsilon(0.52^{m/3-O(1)})\)
because the middle third is this far from both ends of the
entire word. Thus (F92) holds on every such block. Given all
other signs, both the log likelihood and the cost can be replaced
by the sum of their individual block changes from a reference,
plus a constant, at error \(O_\epsilon(m^{-A})\). Indeed the
dependence of a change on letters beyond its two buffers is at
most \(C_\epsilon 0.52^{C_A\log m}\) by the two cut identities
(B1) at the far ends, and there are \(O(m)\) changes.
This estimate does not contain the length of \(v\).
Exponentiating the likelihood and normalizing permits replacement
by independent block laws with total variation error \(O(m^{-A})\).
Multiplication of their characteristic-function estimates yields
(F91) with \(m\) replacing \(n\), uniformly after all specified
letters are imposed.

Convolve with a fixed Schwartz probability having sufficiently
small first absolute moment and compactly supported transform.
The difference of the smoothed density and its translate is
bounded in supremum norm by \(O_{T,h}(\log m/m)\) by integrating
the frequency estimate against \(C|h\xi|\). The centered
range bound above gives convergence in \(L^1\) of this difference
to zero. Undo smoothing on Lipschitz tests and decrease the
first absolute moment, exactly as in (F90). This proves (DT9).

## 4. Proof of the deterministic-chart limit

For a continuous \(\Phi\) of norm at most one we prove
\[
   \int \Phi\,Q_{u,h}(f_p)\,dy
          -\kappa h\int\Phi\,d\mu_p \ \longrightarrow0
                             \quad(u\to\infty)                 \tag{DT10}
\]
uniformly in \(p\). It suffices initially to consider a test
on the symbolic side depending on a fixed number \(d\) of
letters. Indeed approximate \(\Phi\circ T_p\) on each such
cylinder by its value at an arbitrary representative.
Since the oscillation is bounded by the modulus of continuity
at \(0.51^d\), this replacement costs uniformly little in both
the final expectation and the accepted components of (DT5).
The latter have total clipped-increment mass \(O_h(1)\)
by (F47) and their word weights. Denote the resulting test
by \(V_p(w)\), of norm at most one.

Write
\[
 C_{p'}(x)=\int \min(\mathfrak f_{p'},e^x),\qquad
 H_{p'}(x)=C_{p'}(x)-\kappa x,\quad x\ge0 .
\]
The \(H_{p'}\) are bounded and Lipschitz with uniform constants
by (F85); no Poisson correction is needed here. The same proof
works for finite \(p'\) since \(g_{p'}\) is normalized and
has the same uniform variations. Extend each \(H\) constantly
on the negative axis. For positive \(x\),
\[
               J_{p'}(x,h)=\kappa h+H_{p'}(x+h)-H_{p'}(x).
\]
By (DT5) the expression on the left of (DT10), before
subtracting the target, is approximated by
\[
     \sum_{i=1}^m
       \mathbb E_\nu\left[1_{\mathcal A_i} V_p(Z_{n_i})
                 J_{\bar Z_{n_i}p}(u-R_{n_i},h)\right],         \tag{DT11}
\]
where \(\mathcal A_i\) denotes first acceptance at the \(i\)-th
grid point and a bar denotes reversal of the indicated word.
The total error is bounded in the limit by (DT5) and the
uniform test approximation error.

Reserve the first \(m_0=\lfloor r u^2/3\rfloor\) digits as
a smoothing block and write \(Z_{n_i}=zv_i\), \(|z|=m_0\).
Replace the history in \(J\) in (DT11) by \(\bar v_i\).
The new history shares at least \(r u^2/2\) letters with the
old one, and the tested argument is in \((\delta u,2\delta u)\).
By (DT6) the error has an upper limit tending to zero as
\(\delta/\sqrt r\to0\). This bound applies to the **sum**,
independently of the number of grid points, since the
acceptance events are disjoint.

It remains to show cancellation of the \(H\)-differences.
Ignore the earlier-maximum constraint in (DT3) only on times
strictly before \(m_0\). The original and modified first
acceptance rules can differ only if
\(\max_{j\le m_0}R_j\ge u(1-\delta/2)\), of probability
\(O(r)+o(1)\) by the maximal estimate. Their contributions
to (DT11), or just its bounded \(H\)-difference part, thus
differ by at most \(O_h(r)+o(1)\), again independently of
the grid size.

For fixed \(i\), the modified event is the conjunction of
the band test at \(n_i\), absence from the band at all earlier
grid points, and the upper bound on the maximum from \(m_0\)
through \(n_i\). This works because a current maximum test
implies all the preceding maximum tests. Conditional on \(v_i\)
all relevant path values on this time range are
\[
 R_j=R_{n_i}+R_{j-m_0}(p,v_i)-R_{n_i-m_0}(p,v_i)+O(1),
                \qquad m_0\le j\le n_i .
\]
This is the bounded log-likelihood and width concatenation
formula, uniform also in \(j\). Thus replace the event by a
function \(b_i(R_{n_i},v_i)\) between zero and one, Lipschitz
in its first variable uniformly for this fixed grid, by using
the displayed values without the bounded error and interpolating
the height tests across strips of width one in unscaled cost.
The replacement error tends to zero in expectation for the
fixed grid. Indeed a discrepancy requires a tested height or
the tested maximum to lie within a fixed constant of a boundary.
After division by \(u\) the corresponding Brownian coordinates
and the maximum on \([r/3,s_i]\) have no atoms there.
For the same reason, changing the first argument of \(b_i\)
by a fixed \(h\) costs \(o(1)\) in expectation.

Condition on \(v_i\) and the first \(d\) signs. Apply (DT9)
to the uniformly bounded Lipschitz function
\[
        z'\longmapsto b_i(z',v_i) H_{\bar v_i}(u-z').
\]
Use the shift \(-h\) and the last observation on \(b_i\).
The factor \(V_p\) is fixed under the conditioning. It follows
that each modified \(H\)-difference contributes \(o(1)\) to
(DT11). Here the number of grid points is fixed before
\(u\to\infty\). The remaining constant contribution in the
original acceptance rule is
\(\kappa h\,\mathbb E_\nu V_p+O_h(e)+o(1)\).

For clarity, first approximate the spatial test at fixed depth
and choose \(B\) large in (DT5). Take \(r\) small and \(T\)
large so the Brownian probabilities of reaching \(1/2\) before
\(r\), or not reaching 1 by \(T\), are as small as needed
for (DT5). With \(r,T\) fixed take \(\delta\) sufficiently
small for the stability error in (DT11), and only then take
a finite grid fine enough to make the residual missed-band
probability as small as needed. Send \(u\to\infty\) at these
fixed choices. All upper limits of the error can thus be made
arbitrarily small. This proves (DT10) with no history averaging.

For \(\Phi\ge0\), integrate its tail functional between
\(e^u\) and \(e^{u+h}\), and separately between \(e^{u-h}\)
and \(e^u\). Monotonicity in the cutoff and (DT10) bound the
rescaled tail from below and above by the target times
\(h/(e^h-1)\) and \(h/(1-e^{-h})\), respectively, up to \(o(1)\).
Both factors tend to one as \(h\downarrow0\), uniformly
since the target is bounded. Differences of nonnegative
tests give (DT1).

### The exact inverse on the high tails

For each fixed history this also settles the unaveraged
posterior limit in (F83):
\[
 t1_{\{f_p(y)>t\}}\,dy\,\delta_{\Pi_{p,y}}(d\pi)
    \ \Longrightarrow\
       \kappa\,\mathrm{Law}_\nu(T_p(x),\delta_x).               \tag{DT12}
\]
Indeed (DT1) fixes the first marginal. For the barycenter on
inputs, the stopped-prefix test above shows the same limit
\(\kappa\nu\) on every fixed cylinder: on two independent
posterior draws almost all the mass agrees through a common
accepted word by (DT4) and the pair conclusion, up to an error
made arbitrarily small. More explicitly insert a bounded test
on the first \(d\) letters in the decomposition of
\(Q_{u,h}(f_p)\,dy\,\Pi_{p,y}\). On the moderate range in
(DT5), replacing this by the sum of tested component increments
costs at most \(4f_p(1-p_*)\) by testing the largest assigned
component separately. The same high-set bound applies by
domination. Thus (DT10) holds with target \(\kappa h\int V\,d\nu\)
for these input tests, and the monotone squeeze applies to
nonnegative ones. The limiting joint barycenter is supported on
\(y=T_p(x)\). As in (F80), the stationary inverse is a point
mass there almost surely, so the posterior coordinate itself
has the claimed limit. This proof also works along converging
sequences of charts by uniform chart continuity and inversion
at the limiting chart.

In particular for any nonnegative continuous input weight \(g\),
including one that vanishes on an open set, the exact limit is
\[
    t1_{\{f_{p,g}>t\}}\,dy\,\delta_{\Pi_{p,y}}(d\pi)
     \ \Longrightarrow\
         \kappa\int g(x)\,\delta_{(T_p(x),\delta_x)}\,d\nu(x).
                                                                  \tag{DT12a}
\]
Indeed (DT12) at all multiples of the threshold gives, with the
additional coordinate \(z=f_p/t\) restricted to any \(z\ge c>0\),
the same limit multiplied by \(dz/z^2\). Use the indicator
\(z\int g\,d\pi>1\), whose boundary is null in this product
limit. One may take \(c<1/\|g\|_\infty\) for nonzero \(g\).
More generally, for a finite list of signed continuous weights,
the rescaled joint tail field is the image of this product
measure under
\[
            (x,z)\longmapsto
             \big(T_p(x),z g_1(x),\ldots,z g_m(x)\big)
\]
when tested on the weight coordinates away from their common
zero. Normalization by the original unweighted field and
sampling its high tail therefore recovers the joint law of
the continuous weights together with their exact reading.

## 5. Products, coordinate changes and sharp failure under a rough Jacobian

Use the \(k\) independent critical factors in [F §28](fourier.md)
with any additional positive continuous density \(g(x')\)
bounded away from zero and infinity. Put
\[
  U(x)= g(x')\prod_{i=1}^k f_i(x_i),\qquad
  \mu_0=\left(\bigotimes_i\mu_i\right)\otimes g\,dx',\qquad
  c_k=\frac{\prod_i\kappa_i}{(k-1)!}.
\]
Omit the \(x'\) factor when absent. If \(h\) is a bi-Lipschitz
map on a neighborhood as there and \(J=|\det Dh|\), the
observable envelope is \(F(h(x))=U(x)/J(x)\). If \(J\)
has a continuous representative, the **ordinary**, unclipped
tail satisfies
\[
    \frac{t}{(\log t)^{k-1}}\,1_{\{F>t\}}\,dy
                   \ \Longrightarrow\ c_k h_*\mu_0 .           \tag{DT13}
\]
In dimension four with four critical coordinates the coefficient
is \(\prod_i\kappa_i/6\). The loss of one logarithmic power
relative to (F95) is the passage from clipping to the actual tail.

To prove this first omit \(h\) and \(g\). For \(k=1\)
use (DT1). For \(k\ge2\), condition on the first \(k-1\)
locations with \(P=\prod_{i<k} f_i(x_i)\). On \(P\le t/R\)
the last threshold \(t/P\ge R\) allows (DT1) with uniformly
small error as \(R\to\infty\), also uniformly over the
other coordinates in a fixed continuous test by compactness
of its sections in supremum norm. The remaining integral
is against \(P\,dx\) on \(P\le t/R\). Divided by
\((\log t)^{k-1}\) it converges to the corresponding clipped
coefficient and product probability by (F95) for \(k-1\);
the removed tail costs \(O_R((\log t)^{k-2})\) by induction.
Continuous tests suffice by uniform approximation by Lipschitz
ones. The part \(P>t/R\), even multiplied by \(t\), costs
the same lower order by the tail induction. Let \(R\to\infty\).
The smooth factor \(g\) follows by conditioning on \(x'\),
changing threshold by \(1/g\). Consequently, on every fixed
range \(z\ge z_0>0\), the finite measures
\[
  \frac{t}{(\log t)^{k-1}}\,dx\,\delta_{U(x)/t}(dz)
                      \ \Longrightarrow\
              c_k\mu_0(dx)\,\frac{dz}{z^2}.                    \tag{DT14}
\]
Indeed the tail tests for all \(z>0\) just proved determine
this product law, with no mass at infinity. In the change
of variables the additional test is \(J(x)1_{\{z>J(x)\}}\).
When \(J\) is continuous its discontinuity graph has zero
limit mass. Its integral over \(dz/z^2\) is exactly one,
giving (DT13). The same proof works if a bounded representative
is continuous except on a \(\mu_0\)-null set.

For arbitrary bi-Lipschitz coordinates with \(0<m\le J\le M\)
almost everywhere, each subsequential upper-tail measure in
(DT13) lies between
\[
           c_k\frac mM\, h_*\mu_0
       \quad\text{and}\quad
           c_k\big(1+\log(M/m)\big) h_*\mu_0                    \tag{DT15}
\]
in measure order. Indeed pointwise the Jacobian test is bounded
below by \(m1_{\{z>M\}}\) and above by
\(\min(z,M)1_{\{z>m\}}\). Integrate (DT14) with these two
bounds. In particular one always has equivalence of subsequential
limits to the observed singular probability, but exact recovery
using normalized upper tails does not hold at this generality.

### Both constants in (DT15) are attainable by one map

Take one critical factor on the line, \(0<m<M\). On the source
interval choose increasing thresholds \(T_j\to\infty\) and
numbers \(B_j\to\infty\), \(B_j>M\), so that
\((mT_j,B_jT_j]\) are pairwise disjoint. Prescribe a measurable
derivative \(J(x)\) as follows on \(z=f(x)/T_j\in(m,B_j]\).

* On odd \(j\), choose \(J=M\) for \(m<z\le M\), and
  \(J=m\) for \(z>M\).
* On even \(j\), choose
  \(J=\max(m,\min(M,(1-1/j)z))\).

Elsewhere put \(J=m\). The increasing map
\(h(x)=\int_0^x J(s)\,ds\), with the derivative extended by
\(m\) off the interval, is bi-Lipschitz on the line. At
\(t=T_j\) the part \(z>B_j\) costs \(O(1/B_j)\) by (F47),
and \(z\le m\) never contributes. On odd indices the lower
test is realized identically, and on even indices the upper
test is realized up to an error \(O(M/j)\) on \(z>m\).
Thus both bounds are sharp even for one fixed coordinate
change. In particular there need not be an ordinary tail constant.

The normalized probability can also fail. Choose a division
point of the source with positive \(\mu_0\)-mass on both sides
and zero mass at the point. Apply the two prescriptions in
opposite parity on the two sides. The same proof, now testing
each side, gives different relative limiting weights, alternately
\(m/M\) and \(1+\log(M/m)\), interchanged along the two
subsequences. This counterexample extends to dimension four
with one critical direction by taking the identity on the
other coordinates and a constant smooth density. The clipping
theorem (F95) still applies to all these maps.

## 6. A quenched Bessel law on ordinary length fibers

A further consequence of the signed increment estimates is a
conditional limit for the posterior of (F68). Write
\(\mathbf R(t)=|\mathbf B(t)|\) for the radius of a standard
three-dimensional Brownian motion started at zero. Use
\[
        X_{p,N}(s)=R_{\lfloor Ns\rfloor}(p,z)/\sqrt N
\]
with interpolation. Let \(A>0\) be fixed and choose an arbitrary
base history \(p_0\). For every \(H\in L^1(\Gamma_{p_0}^A)\)
and bounded continuous path test \(V\) on any fixed compact
time interval,
\[
   \sup_p
   \left\|(T_p)_*\Big[H
       \big(V(X_{p,N})-\mathbb EV(-v\mathbf R)\big)
                                  \Gamma_{p_0}^{A}\Big]\right\|_{\rm TV}
                                       \longrightarrow0 .       \tag{DT16}
\]
The convergence is uniform for \(H\) in compact subsets of that
\(L^1\) space. The norm of a signed measure here is its total
variation mass. In particular this is independence against
**arbitrary varying scalar tests**, stronger than the coupling of
the path under a fixed hard barrier in (F73).

For each fixed \(p\), disintegration gives
\[
  \int\left|
         \int V(X_{p,N})\,d\Pi_{p,y}
                        -\mathbb EV(-v\mathbf R)\right|\,dy\to0 \tag{DT17}
\]
on the unit hull, using the full-support critical case.
This is convergence of conditional expectations in length mean,
without a pointwise-in-\(y\) claim.

### Uniform density approximation with a path multiplier

Use dyadic width time \(\ell_i=-\log_2 W_{Z_i}\) and let
\(R_p(t,z)\) interpolate \(R_i(p,z)\) at these times. We first
claim the following uniform late-variation estimate for a
finite list of times \(t_l\ge0\), real coefficients
\(\theta_l\), and a fixed bounded cylinder function \(b\):
\[
   W_{p,N}(z)=\exp\!\left(\frac{i}{\sqrt N}
             \sum_l\theta_l R_p(t_l,z)\right),\quad N\ge1.
\]
The \(t_l\) are arbitrary and may vary. If \(a\) is any fixed
barrier, then
\[
 \lim_{j\to\infty}\sup_{p,N,t_l}
    \big\|\lambda-P_j\lambda\big\|_{\rm TV}=0,\qquad
    \lambda=(T_p)_*(b W_{p,N}\Lambda_p^a),                     \tag{DT18}
\]
where \(P_j\lambda\) spreads each cell mass uniformly within its
level-\(j\) cell. The analogous assertion for \(W=1\) is already
in (F50) and its extension to cylinder tests.

To verify this version start with the finite measures
\(\sqrt{1+J}g_J^a\nu\) in §15 of F. Repeat the argument there
with \(b W_{p,N}\). For large tested \(j\) the defining cut
has already read the cylinder test. In the part with cost near
the barrier all absolute estimates are unchanged. In the part
well below the barrier use the weighted signed cancellation
(F28)–(F32) with the penalty \(b_n^0(t)=-2(t-n)_+\) and the
polynomial allowance of §15. Here are the checks on the
additional multiplier.

* At every cut \(w\), the remaining exponential is the same
  expression with the interpolated conditional future cost
  \(R^w\) started at zero and times \((t_l-\ell_w)_+\).
  All earlier values give a scalar of modulus at most one.
  Within an assigned parameter cluster, the residual times differ
  by the error in the scale coordinate up to a bounded factor.
  The interpolation slopes are uniformly bounded. The log
  likelihood and width errors of **all** possible future words
  are exponentially small in the common terminal length by
  (B1) and summable chart forgetting. Thus freezing the multiplier
  at a reference word is valid with the same power savings as
  in (CC5), independently of how far the test extends.
* After the box of depth \(\lfloor(1-2\delta)k\rfloor\)
  in the mixture proof, the residual times have the form
  \((n+t_l-J)_+\) with \(n\) the remaining horizon of (F30).
  The chart and conditional likelihood freeze on the two end
  thirds with the same errors. With \(n\) unfrozen the extra
  multiplier has modulus one and is uniformly Lipschitz in
  \(n\), with bound independent of \(N,J,t_l\). Thus the
  ordered maximal-transform estimate (F30) is unchanged:
  differentiating this extra factor yields one further bounded
  common multiplier on each sublevel set of the old score.
  The probability allowance \(P\) and its conditional versions
  are unchanged since they only test the original barrier.
  This is precisely the argument of (CC6) retaining the two
  factors of \(P\) in (F30).
* Consequently the squared box averages still have the
  free-middle gain, and the subsequent angular estimate
  uses the unweighted future. The no-good-cut error in (F31)
  is estimated absolutely using the original survival bound.
  The light-cell bound in (F32) is also unchanged. Real and
  imaginary parts of signed child tests are both permitted.

These observations give the same summable upper bounds in
(F50), uniformly over the indicated multipliers. For each
fixed \(p,N,t_l\) the multiplier is continuous on the shift,
so finite measures converge weakly to the weighted limit.
The projected limits are absolutely continuous by domination
by \((T_p)_*\Lambda_p^a\). Thus the cell discrepancies converge
at every fixed level, and the uniform sum estimate passes
through any finite number of levels. Increase the latter
endpoint and use differentiation of the limiting \(L^1\)
densities. This proves (DT18).

### Passing to the common reference and to the conditional limit

Bounded distortion gives a uniform constant \(C\) with
\(|R_i(p,z)-R_i(p_0,z)|\le C\). Choose \(a=A+C+1\).
Then \(\Lambda_p^a\) agrees with \(\Gamma^\infty\) on
\(\{S_{p_0}\le A\}\) and is dominated by
\(\Gamma_{p_0}^{a+C+1}\) everywhere. Extend \(H\) by zero
outside this first set. Approximate the extension in \(L^1\)
of the latter fixed finite measure by bounded cylinder
functions. This proves (DT18) with the input
\(H\Gamma_{p_0}^A\) in place of \(b\Lambda_p^a\), since
neither projection nor cell averaging increases total variation.

Under a normalized positive hard measure, (F73) gives the
functional convergence to \(-v\mathbf R\). Moreover the
convergence holds against every fixed bounded cylinder test
on the sign input. Indeed in the dyadic construction of §24,
after any fixed dyadic index the three-dimensional Brownian
increments are independent of all earlier blocks, including
the signs through that index. The fixed initial segment is
negligible after rescaling, and the strong approximation error
divided by \(\sqrt N\) tends to zero uniformly on a compact
time interval. Approximation gives the same assertion against
all integrable tests. A zero-mass hard measure is trivial.

The width law of large numbers continues to hold under the hard
measure by (F74): through depth \(n\) the likelihood is bounded
by \(C_A(1+n)\), which preserves summability of the exponential
deviations for the widths. It follows by tightness of the scaled
paths that taking \(t_l=\chi Ns_l/\log2\) in the exponentials
above gives the same asymptotic tests as evaluation at symbol
times \(Ns_l\). These approximations are uniform in \(p\)
because the width and cost differences at every index are
bounded independently of the starting chart.

Fix a coarse cell level \(j\). Along any sequence of charts pass
to a convergent subsequence, using compactness of the space of
finite and infinite histories with termination allowed.
The scalar maps converge uniformly. For
\(\Gamma_{p_0}^A\)-almost every input the limiting value is not
on a grid boundary, since this measure projects absolutely
continuously in every chart by the common reference comparison.
Thus the finitely many cell indicators may be replaced by their
limits in all integrals with this fixed \(H\). The stable path
convergence just proved now gives (DT16) after applying \(P_j\)
for finite characteristic functions. Remove \(P_j\) by (DT18)
and then extend to any bounded continuous path test by tightness
and uniform approximation on compact sets by finite cylinder
tests. Equivalently one may test arbitrary bounded functions of
the scalar and use joint subsequential limits, where the finite
characteristic functions determine the path law. A finite-net
argument in \(L^1\) gives the compact-family assertion.

Finally use \(p_0=p\), \(H=1/f_p(T_p(x))\) on each hard measure.
It is integrable there since the projected hard density is at
most \(f_p\). Sending \(A\to\infty\) costs vanishing length
mass by (F68), positivity of \(f_p\) almost everywhere and
monotone convergence. This proves (DT17). Conditional
independence consequently holds in distribution for any fixed
number of independent posterior draws at a common length point:
for product tests replace their conditional expectations one
at a time using (DT17).

## 7. The law of a high peak and the common microscopic prefix

Normalize \(\Theta_{p,u}\) of §1 to a probability. Thus \(y\) is
sampled uniformly in length on \(f_p>e^u\), and \(x\) is drawn
from its exact length posterior. Write
\[
     X_u(t)=u^{-1}R_{\lfloor u^2t\rfloor}(p,x),\qquad
     T=\inf\{s\ge0:vB(s)=1\}
\]
with polygonal interpolation and \(B\) standard Brownian motion.
For this section \(T\) denotes the random hitting time.
Let \(\mathbf B\) be independent standard three-dimensional
Brownian motion.

**Theorem DP.** With uniform convergence on compact time
intervals as path topology,
\[
       X_u\Longrightarrow
       X(t)=\begin{cases}
          vB(t),&t\le T,\\
          1-v|\mathbf B(t-T)|,&t>T .
       \end{cases}                                               \tag{DT19}
\]
For any fixed number of independent posterior draws at the same
high reading, the pre-hit Brownian path and \(T\) are common,
and the post-hit radial motions are independent conditionally
on that common stopped path, with their usual laws. In particular
if \(L_u\) is the common prefix length of two such draws,
\[
       L_u/u^2\ \Longrightarrow\ T,\qquad
       \Pr(T\le t)=2\overline\Phi(1/(v\sqrt t)),\quad t>0.        \tag{DT20}
\]
Here physical resolution has been replaced by the observed height
of the infinite-resolution density. Contrast the finite-horizon
meanders in [CM](check-contact.md): the random common duration
here is a first hitting time, and the subsequent conditioning
extends forever.

### The path until a near-top hit

Let \(\tau=\min\{i:R_i>u-B_0-1\}\), with \(B_0\) fixed large,
and use a cemetery value if it fails to exist. For every bounded
Lipschitz test \(V\) of a stopping time and a stopped path,
\[
 \lim_{B_0\to\infty}\limsup_{u\to\infty}\sup_p
 \left|
    \int V(\tau/u^2,X_u(\cdot\wedge\tau/u^2))\,d\Theta_{p,u}
          -\kappa\,\mathbb E V(T,vB(\cdot\wedge T))
 \right|=0.                                                      \tag{DT21}
\]
Here \(\Theta\) is unnormalized; the cemetery contribution
vanishes by (DT2). We explain the extension of the proof
of (DT10) to this varying test.

First average the indicator in height by using
\(Q_{u,h}(f_p)\,dy\,\Pi_{p,y}\), for any fixed \(h>0\).
One can just as well use \(Q_{u-h,h}\) **with the same**
\(\tau\) and scaling \(u^2\) in the test. Both measures are
bounded by \(C_h\Theta_{p,u-h}\). Outside mass
\(O_h(e^{-cB_0})\), the stopped prefix through \(\tau\)
has law dominated by \(C_h(1+B_0)\nu\), by the same replacement
as in §1 on the band \([u-B_0,u+B_0]\).

In the proof of (DT5) replace the path test by its value
at the accepted word, stopped at that word's length.
Every accepted word precedes \(\tau\) for large \(u\).
Under the ordinary sign law the change tends to zero in
expectation as \(\delta\downarrow0\) after taking \(u\to\infty\),
apart from unassigned paths. Indeed the accepted time is
between the first hits of \(1-2\delta\) and \(1-(B_0+1)/u\)
in the scaled path, up to one time step. Their difference
vanishes in this iterated limit by Brownian first passage and
continuity. Functional tightness gives the path comparison on
each compact interval. The estimate transfers to the above
height-averaged measures by domination, with \(B_0\) kept fixed
while choosing the grid. The replacement argument (DT5)
with bounded tests of the assigned words is then valid exactly
as for (DT12).

In (DT11) the word test is now allowed to depend on all
digits through \(n_i\). Before applying (DT9), replace the
first \(m_0\) steps of this path by zero and use only the
suffix costs from a fresh chart thereafter. The time
coordinate \(n_i/u^2\) is unchanged. The supremum path
change is bounded by
\(u^{-1}(\max_{j\le m_0}|R_j|+C)\) by bounded distortion.
Its expectation under \(\nu\) is \(O(\sqrt r)+o(1)\).
Since the events are disjoint and the increments \(J\) are
uniformly bounded, the **sum** of errors is of this order
for a fixed Lipschitz test. Now the test is fixed by the
specified suffix in (DT9). The other replacements and the
cost smoothing in §4 apply unchanged. Reversing the small
initial-segment replacement in the constant term recovers
\(\kappa h\) times the ordinary expected stopped test,
up to the stated errors. That expectation tends to the
Brownian one by the same first-passage argument.

For nonnegative \(V\) the two height intervals squeeze
the ordinary tail against this test because it is held fixed
through the integration in height. First let the grid errors
vanish for each fixed \(B_0,h\), then take \(B_0\to\infty\)
and \(h\downarrow0\) in this order. This proves (DT21)
by differences. The pair argument of §1 shows that through the
accepted time all copies agree except for arbitrarily small
mass. The same first-passage comparison brings their stopped
paths to the common limit and their common prefix length
to at least \(T\) in rescaled units, in every joint limit.

### The trajectory after the near-top hit

The tail probability in input notation has unnormalized weight
\(e^u1_{\{f_p(T_p x)>e^u\}}/f_p(T_p x)\) against
\(\Gamma^\infty\). This is a measurable scalar test bounded
by one. Retain only words hitting the level of \(\tau\) and
multiply additionally by \(G(S_p-u-B_0)\). The total
discarded mass is \(O(e^{-cB_0})\) by (DT2).
Given a first-hit word \(w\), the remaining measure before
the scalar test is
\[
            \nu[w] H_w(z)\,\Gamma^\infty(dz)
\]
with \(p_w=\bar w p\) and
\[
 H_w(z)=g_w(z)\,G\!\left(
      R_w-u-B_0+
       \sup_{i\ge0}\left\{R_i(p_w,z)+
          \log\frac{\nu[w(z|_i)]}{\nu[w]\nu[z|_i]}\right\}\right).
\]
This follows by (F69). The earlier values through \(w\)
cannot affect the upper cutoff for large \(B_0\), by bounded
overshoot. Since \(R_w-u\in[-B_0-1,-B_0-1+C]\), the
functions \(H_w\) are supported on \(S_{p_0}\le 2B_0+C'\)
at a fixed reference chart. For fixed \(B_0\) they lie
in a compact family up to closure in \(L^1\) of this hard
measure. Indeed the parameters are the two histories
\(\bar w,p_w\) and the bounded offset \(R_w-u\).
Both the prefix log-likelihood correction and \(g_w\) use
the first history by (B1), uniformly at all depths.
The remaining costs vary with the second history by the
summable estimate in (DT6). The supremum retains these
uniform bounds, and the cutoff is Lipschitz. Total boundedness
follows from the compact parameters and finite hard mass.

Apply (DT16) at \(N=u^2\), or its nearest integer with the
immaterial time and scale adjustment, to each such continuation.
The scalar test depends on the remaining signs only through
\(T_{p_w}(z)\), by affine restriction, and may vary arbitrarily
with the word. The future cost process relative to its initial
value differs by only \(O(1/u)\) from the normalized residual
one. Thus every bounded Lipschitz test of the future path
can be replaced by its expectation under \(-v\mathbf R\)
with total error \(o(1)\) at fixed \(B_0\), even against
a bounded test of the entire stopped prefix and the scalar.
Sum the uniform errors with the weights \(\nu[w]\) of the
prefix-free hitting words. Tightness holds by the same
domination by the common finite hard measure. The argument
works for each posterior copy conditional on the common
scalar, one factor at a time, since the other draws contribute
only a bounded scalar test. Restore the discarded mass and
let \(B_0\to\infty\) after \(u\to\infty\).

Gluing the stopped path and the independent continuation,
with \(R_\tau/u=1+O((1+B_0)/u)\), proves (DT19).
The time \(T\) is the unique maximizer of the limiting path:
Brownian motion is strictly below one before the first hit,
and the three-dimensional radius is positive at all strictly
positive times almost surely. To check the upper bound in
(DT20), include the common prefix length in a joint limit
using the compactified half-line. Agreement to a time
strictly beyond the hit would force equality of two independent
radii on a nonempty subsequent interval, a null event by the
continuous distributions at fixed positive times. More formally
test this with rational times at which both rescaled paths
would still agree. The reverse inequality was proved after
(DT21). Reflection gives the displayed distribution.

### The cost of the actual posterior at these peaks

On the same probability space the conditional information
process has the joint limit
\[
 \frac{-\log\Pi_{p,y}[x|_{\lfloor u^2 t\rfloor}]}{u}
    \ \Longrightarrow\
    \begin{cases}
       0,&t\le T,\\
       v\inf_{s\ge t-T}|\mathbf B(s)|,&t>T .
    \end{cases}                                                 \tag{DT22}
\]
The second line, as a process in elapsed time, has the law
of a Brownian running maximum of variance rate \(v^2\),
by the direct kernel calculation in F §25.

Indeed \(\log f_p(y)/u\to1\) in probability by (F47) and
(DT1). On \(S_p\le u+B_0\) the tail measure is dominated by
\(\Gamma_p^{u+B_0}\). Thus (F71) and a polynomial union
over indices on each compact time window, with tolerance
\(\eta u\), identify the left side up to \(o_{\Pr}(1)\)
with \(1-u^{-1}\sup_{i\ge\lfloor u^2t\rfloor}R_i\);
the omitted high costs have mass \(O(e^{-cB_0})\).
At zero one may also use (DT2).
For passage to the infinite future supremum we give the
tightness check. In the post-hit representation above, at
fixed \(B_0\) the residual law is dominated by a constant
times the single finite hard measure at \(p_0\).
Under it (F73) couples the residual costs to
\(-v|\mathbf B(i)|\) with error \(O_x(i^{0.32})\), bounded
chart changes being immaterial. Almost surely this error is
eventually at most half the radius term, by the lower growth
bound \(i^{0.46}\) in F §25. The probability that a fresh
three-dimensional radius after time \(A u^2\) ever enters
the ball of radius \(C u\) is \(O(C/\sqrt A)\) by the
harmonic-function hitting bound there. This makes all the
necessary future suprema tight after time rescaling, taking
\(A\to\infty\) at fixed \(B_0\), then removing the barrier
tail. On bounded intervals the future-supremum operation
is continuous in the uniform norm. This proves (DT22).

## 8. Checks on the later inputs from F

The active-measure and pooled-stopping estimates are checked
also in [the posterior chapter §1](posteriors.md). The following
are the additional points used or checked here. DT does not
use either pointwise excursion integral test.

* In (F49) the deterministic-horizon stopped martingale has
  constant expectation against any event decided before the
  truncation time. The limit of the crossing contribution
  exists by the bounded overshoot, without requiring integrability
  of the crossing **time**. The reflection lower comparison at
  nonpositive starting allowance has value zero. For the upper
  comparison the continuous excursions of the exit embedding
  add only a bounded allowance to the height. These errors
  ultimately cost \(O(\Pr(\rho_b>m))\) after the initial cut.
  The time comparison uses unconditional deviations, so it
  does not assert independence of exit times from the path.
* The three pieces of (F51) use survival at the beginning,
  reversed survival at the end, and concentration in an
  \(O(1+H)\)-interval in the middle. For the last
  \(O(J^{2/3})\) width levels of (F50), the depth restriction
  leaves \(O(J^{2/3})\) possible indices with bounded repeated
  use per path. Multiplying by \(J^{-3/2}\sqrt J\) gives
  \(J^{-1/3}\), before logarithmic factors. In (F58) the
  Taylor error with \(m=J^{1/4}\) is \(O_a(J^{-1/4})\)
  and the surviving-height error is \(O_a(J^{-1/8})\).
  Boundary strips at depth \(m/4\) cost exponentially little
  by the near-one interval estimate. The fine-grid maximal
  argument therefore has a summable subsequence with consecutive
  bit-count ratios tending to one.
* In (F54) the stopped concave test loses at least the conditional
  variance on the tested strip. It has bounded range before
  crossing and on the overshoot, even though there is no lower
  barrier for the original walk. The same conditional proof
  from a later stop is what supplies the extra survival factor
  in (DT7). For (F52) this uniform-in-height estimate is needed;
  the fixed-barrier convergence rate of (F58) alone would not
  give (DT2).
* The restriction identity in (F68) follows by taking a later
  surviving cylinder partition and subtracting the two stopped
  expectations. The remainder is bounded by
  \(C_{a,b}\Pr(\rho_a>n)\). Increasing the hard levels in
  the finite-prefix inequalities gives (F69), because the
  likelihood factor on the residual input is continuous and
  uniformly bounded on both sides. The summation in (F71)
  uses the stopped martingale to control the mean remaining
  distance to the barrier, avoiding any growth in the cut index.
* In (F73) the ratio of the coupled block error to the starting
  distance is \(O(n^{0.32-0.4})\), summable on dyadic blocks.
  The radial coupling along the current vector accumulates
  **additive** errors by the norm inequality, not their products.
  For (F76), \(1.2\cdot0.46>0.52\) confines the needed future
  infimum, and \(1.2\cdot0.32<0.4\) keeps the approximation
  smaller than the stated power. The unchanged-maximum and
  new-maximum kernels there sum to the radial transition density
  divided by the new radius, which is precisely the asserted
  conditional uniform distribution.
* In (F77) and (F96), discarding levels \(D_n>n^{0.05}\)
  on the divergent dyadic test removes only a summable series.
  For \(k\) independent coordinates the simultaneous small-ball
  cost is order \(D_n^{-k}\); the extra geometric factor in
  the pair estimate is summable on the dyadic indices. The
  upper excursion test of (F64) instead uses a single volume
  maximal inequality after the coordinate change. No product
  of independent maxima over different radii is used in (F94).
* In (F85)–(F93) the stationary argument uses an integrable
  nonnegative defect and endpoint shifts of bounded functions.
  Its square estimate is integrated in history. Pointwise
  application to a prescribed history would require a further
  argument. The proof above uses only the uniform clipping
  estimate and the free-block calculation from that section,
  and replaces the history average by (DT5)–(DT9).
