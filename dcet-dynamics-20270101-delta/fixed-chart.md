# From averaged estimates to every prescribed chart

Fix any weak cosine parameter with \(S>1\), where \(P(S\phi)=0\).
Use the Gibbs law \(\mu=\mu_S\) and let \(T_q\) range over all finite
and infinite normalized charts, including the empty one. The assertions
refer to the fixed parameter, with no exceptional strengths.

**Theorem.** There is \(s_*>0\) such that all these projections have
densities satisfying
\[
          \sup_q\left\|\frac{d(T_q)_*\mu}{dy}\right\|_{H^{s_*}(\mathbb R)}
                               <\infty .                         \tag{FC1}
\]
In particular every scalar support has positive length, including the
original forecast and every one of its cylinders. In conjunction with
[the zero-pressure theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md)
this proves the fixed-parameter equivalence
\[
             |T_q(\Sigma)|>0\quad\Longleftrightarrow\quad S>1       \tag{FC2}
\]
in every chart. In the disconnected regime this includes the case
where the actual stationary sign law projects to a singular measure.
The width-equilibrium input in (FC1) serves to measure the support.

The argument uses [the averaged Sobolev estimate (B14)](bridges.md)
and [the all-location congestion exponent (1)](intervals.md). A
compactly supported wavelet at small scale sees only a few competing
cylinders relative to the total number of cylinders. The sharp
exponent of that count cancels the Gibbs mass-to-width deficit exactly.
The remaining subpower loss is absorbed by positive Sobolev order.

## 1. Weighted estimates in the stationary ensemble

Fix \(0<s<\min(0.004(S-1),0.02\gamma)\) from (B14), decreasing it if
needed so \(s<1/10\). For any bounded real Borel \(h\) on the shift,
\[
   \int\big\|(T_p)_*(h\mu)\big\|_{H^s}^2\,d\mu(p)
                                    \le C\|h\|_\infty^2.          \tag{FC3}
\]
We use the distribution norm, infinite if the measure has no
corresponding density. Indeed normalize to \(\|h\|_\infty\le1\).

In the proof of (B14) the long-depth absolute estimate survives
domination. Equation (B16) acquires the factors \(h(wx)h(wy)\).
They are bounded, and \(w\) is fixed after conditioning on the
history prefix \(v\) used in that proof. Every box estimate was for
arbitrary bounded future weights. The freezing error uses absolute
values, and hence needs no regularity of \(h\). The low-frequency
bound follows by total variation. This proves (FC3).

For each word \(w\) let \(g_w\) denote the density relative to \(\mu\)
of the continuation given \(w\). By [bridges §6](bridges.md),
\(g_\varnothing=1\), the densities lie between fixed positive bounds,
and if \(w,w'\) end in the same \(j\) symbols then
\(\|g_w-g_{w'}\|_\infty\le C\,0.52^j\). Put
\[
                  M(p)=\sup_w\|(T_p)_*(g_w\mu)\|_{H^s}.
\]
Then
\[
                       \int M(p)^2\,d\mu(p)<\infty.                \tag{FC4}
\]
Indeed telescope \(g_w\) along its successive suffixes, using
\(d_u=g_u-g_{\sigma u}\) for each nonempty word \(u\) with
\(\sigma\) deleting its first sign. By the triangle inequality and
(FC3),
\[
  \|M\|_{L^2(\mu)}
      \le C+\sum_{j\ge1}\left(\sum_{|u|=j}\int
             \|(T_p)_*(d_u\mu)\|_{H^s}^2d\mu(p)\right)^{1/2}
      \le C+C'\sum_{j\ge1}2^{j/2}0.52^{j-1}<\infty.
\]
This simultaneous estimate allows dependence between the initial
word and the chart used for its continuation.

## 2. A compact wavelet and a deterministic chart

Fix a smooth compactly supported mean-zero function \(\Psi\) whose
Fourier transform does not vanish for \(1\le|\xi|\le2\), for example
the derivative of a sufficiently narrow smooth probability bump.
Write \(\Psi_t(y)=t^{-1}\Psi(y/t)\). By Plancherel
\[
                       \|\Psi_t*\rho\|_2\le C t^s\|\rho\|_{H^s}.
\]

Take \(t\) small, \(u=t^{2/3}\), and an arbitrary starting chart \(q\).
Stop the symbolic words \(w\) at first width \(W_w(q)\le u\).
The widths \(W=W_w(q)\) are comparable to \(u\).
The input may even be the continuation given any fixed preceding
word \(a\), whose density is \(g_a\). Each stopped word has
mass \(b_w\asymp\mu[w]\asymp u^S\) and conditional continuation
\(g_{aw}\mu\). We will need two elementary observations.

* The support after applying \(\Psi_t\) to a stopped piece lies in
  its hull enlarged on both sides by \(O(t)\). Thus the number of
  pieces meeting any point is at most
  \(u^{-(S-1)-o(1)}\) uniformly by (1) of [intervals](intervals.md).
* The cylinders \([\bar w]\) for reversed stopped words need not
  be disjoint but have bounded multiplicity. Indeed
  \(a_{\bar w}=a_w\asymp W_w(q)\asymp u\), using the reversible
  minor scale of [bridges §6](bridges.md). Along a branch the scale
  ratios are at most \(0.51\), so only a bounded number can belong
  to this band. Also \(\mu[\bar w]=\mu[w]\).

Put \(d=t/W\asymp t^{1/3}\).
The normalized restriction in the stopped piece has chart
\(T_{\bar w q}\). For every infinite \(p\in[\bar w]\),
\[
       \|T_{\bar w q}-T_p\|_\infty\le C\,0.52^{|w|}
                        \le C u^{0.9}=C t^{0.6}
\]
by chart forgetting and \(0.49^{|w|}\le W\le u\).
A translation of a kernel by distance \(l\) costs at most
\(l\|\Psi_d'\|_2=C l d^{-3/2}\) in \(L^2\).
Thus for each such \(p\),
\[
 \|\Psi_d*(T_{\bar w q})_*(g_{aw}\mu)\|_2
     \le C d^s M(p)+C t^{0.6}d^{-3/2}
     \le C t^{s/3}(1+M(p)).                                    \tag{FC5}
\]

The original piece is an affine image of the normalized one, with
scale \(W\) and mass \(b_w\). Its squared wavelet norm at scale \(t\)
is therefore \(b_w^2/W\) times the square of the left side of (FC5).
Average the right side over \(p\in[\bar w]\) with normalized \(\mu\).
Apply pointwise Cauchy–Schwarz before integrating the squared sum of
the original pieces. This gives
\[
 \begin{split}
 \|\Psi_t*(T_q)_*(g_a\mu)\|_2^2
  &\le C u^{-(S-1)-o(1)}t^{2s/3}
      \sum_w\frac{b_w^2}{W\mu[\bar w]}
                       \int_{[\bar w]}(1+M(p)^2)d\mu(p)\\
  &\le C t^{2s/3-o(1)} .
 \end{split}                                                    \tag{FC6}
\]
Indeed the fraction is \(O(u^{S-1})\), cancelling the multiplicity,
and the reversed cylinders have bounded overlap. Now use (FC4).

Dyadic summation in (FC6) gives (FC1) for every \(s_*<s/3\),
uniformly even in the preceding input word \(a\). This uses the
strictly positive minimum of \(|\widehat\Psi|\) on the chosen
annulus, with low frequencies bounded by total mass. Taking
\(a=\varnothing\) and using Cauchy–Schwarz gives a uniform positive
lower bound for \(|T_q(\Sigma)|\). Each subcylinder is an affine
copy of a chart, so it has length at least a fixed multiple of
its hull width. In particular for all \(y\in K_q,\ 0<t<1\),
\[
                    |K_q\cap[y-t,y+t]|\ge c t .                 \tag{FC7}
\]
Just take a coding of \(y\) and stop at width \(t\).
At \(S<1\) the cylinder sum gives zero length, and at \(S=1\)
the January zero-length theorem applies. This proves (FC2).

## 3. Lebesgue equivalence and typical extremal fibers

For every \(q\) the projected law \(\sigma_q=(T_q)_*\mu\) is actually
**equivalent to Lebesgue measure restricted to its support**.
Indeed if a Borel set \(E\subset K_q\) is null for \(\sigma_q\), in
every cylinder its affine preimage is null for the normalized
conditional projection. By (FC1) for those projections and
Cauchy–Schwarz the length of the complement of \(E\) in the cylinder
hull is at least \(c\) times the hull width. At any \(y\in E\)
stopping at width \(t\) contradicts Lebesgue density one in \(E\).
Thus \(E\) has zero length.

Let \(\mu_{q,y}\) be the exact posterior on symbolic inputs given
\(T_q=y\). For every fixed positive-pressure chart,
for Lebesgue-almost every \(y\in K_q\) and
\(\mu_{q,y}\)-almost every \(z\), write \(Z_n=z|_n\). Then
\[
   -\log\mu_{q,y}[Z_n]
              =(S-1)(-\log W_{Z_n}(q))+O(\log n).               \tag{FC8}
\]
In particular almost every fiber in this length sense has Hausdorff,
packing and Assouad dimension exactly \(S-1\) in the symbolic metric
with cylinder scales \(W_w(q)\). These are not just estimates of
maximal counts at finite resolution.

**Proof.** Let \(f_q\) be the density of \(\sigma_q\), and \(f_w^*\)
the density of \((T_{\bar w q})_*(g_w\mu)\). Let \(c_w\) be the
left endpoint of the original cylinder and \(W_w=W_w(q)\).
For \(\sigma_q\)-almost every \(y\), simultaneously in the words,
\[
  \mu_{q,y}[w]=
       \frac{\mu[w]}{W_w}\,
        \frac{f_w^*((y-c_w)/W_w)}{f_q(y)} .
\]
This follows by integrating the two sides against \(f_q(y)dy\).

If \(X\) is sampled from any of these normalized densities \(f\),
then uniformly for \(L\ge1\)
\[
     \Pr\{f(X)<1/L\}\le1/L,\qquad
     \Pr\{f(X)>L\}\le C/L .
\]
Use support length at most one for the first bound and uniform
\(L^2\) for the second. Condition on \(Z_n=w\), take \(L=n^2\)
and use summability. Since \(\mu[w]\asymp W_w^S\) and the original
density is positive and finite almost surely, this proves (FC8)
by disintegration and Lebesgue equivalence. In the cylinder metric
(FC8) gives exact posterior dimension \(S-1\). The matching upper
bound for all fibers is [the Assouad theorem (3)](intervals.md).

Also, writing \(\chi=-\int\phi\,d\mu,\ \chi_2=-\int\xi\,d\mu\),
the same conditional laws are exact dimensional with dimension
\((S-1)\chi\) in the usual metric \(e^{-|z\wedge z'|}\) and
\((S-1)\chi/\chi_2\) in predictive state distance. Apply the
ergodic theorem before disintegration and [the comparison (D3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md)
on each newest-sign cylinder. There is no assertion that these last
two values maximize dimensions for these different metrics.

## 4. The actual stationary law above the entropy threshold

Return to the **actual** sign law \(\nu\), Gibbs for \(\psi\).
Use \(h=h_\nu,\ \chi=-\int\phi\,d\nu\). We allow \(g_a^\nu\nu\)
as input, the continuation given any finite word \(a\), including
the empty word. There is no requirement that the unprojected
order-two dimension be greater than one.

**Theorem.** If \(h>\chi\), for **every** chart \(q\) the projected
sign law has a density. For each finite \(p>1\) the exact criterion
for this density to belong to \(L^p\) is
\[
                     P(p\psi-(p-1)\phi)<0 .                     \tag{FC9}
\]
Whenever (FC9) holds, it has positive fractional Sobolev order in
\(L^p\), uniformly over \(q,a\) at the fixed parameter and order.
In particular the projected law is equivalent to length restricted
to \(K_q\). If \(h\le\chi\), the projected law is singular in every
chart. Thus absolute continuity has a strict entropy threshold
with no parameter or initial-chart exception in this window.

The proof uses an \(L^1\) version of wavelet transfer. Unlike
\(L^2\), the \(L^1\) triangle inequality consumes no overlap factor.
We first obtain an averaged \(L^2\) estimate after discarding a set
of symbolic inputs of exponentially small probability at each scale.

### 4.1. Removing heavy words at a frequency band

Assume \(h>\chi\) and set \(\delta=(h-\chi)/2>0\).
Let \(R\) be large dyadic and \(m=\lceil\zeta\log_2 R\rceil\)
for a small fixed \(\zeta>0\) chosen below. Call \(x\) good if for
every \(n\ge m\),
\[
                 \nu[x|_n]/a_{x|_n}\le e^{-\delta n}.
\]
Use the minor scale \(a_w=N_2(w)/N_1(w)^2\). The complement has
probability \(O(e^{-cm})\) for some \(c>0\), since the log ratio
is \(S_n(\psi-\phi)+O(1)\) with strictly negative mean
\(-2\delta\) per sign. Explicitly the pressure derivative at zero
of \(P(\psi+t(\psi-\phi+\delta))\) is \(-\delta\). Use a small
positive \(t\), the Gibbs exponential-moment bound and geometric
summation. Let \(G_R\) be the good event.

Take a smooth nonnegative cutoff \(A\) equal to one on
\(1/4\le|\xi|\le4\), supported in \(1/8\le|\xi|\le8\). For every
fixed bounded future weight \(H\) there exists \(b>0\) independent
of \(H,R\) such that
\[
 \int\int A(\xi/R)
     \left|\widehat{(T_p)_*(H1_{G_R}\nu)}(\xi)\right|^2
             d\xi\,d\nu(p)\le C R^{-b}\|H\|_\infty^2.            \tag{FC10}
\]
Normalize \(\|H\|_\infty\le1\). Repeat the signed-band argument
[bridges §7](bridges.md) using the actual law in (B10).
The conditional density for a continuation after \(w\) is now exactly
\[
             g_w^\nu(x)=\langle V_1(\bar w),V_1(x)\rangle
\]
by (B1). Hence it has precisely the required uniform variation and
positive bounds. Reversibility and (B16) hold with this law, and
the only extra weights are the factors \(H(wx)1_{G_R}(wx)\) and
the conjugate analog for \(wy\). They are bounded by one.
Here are the changes in the two ranges.

For each \(n\ge m\), a common word contributing to this integral
has \(\nu[w]/a_w\le e^{-\delta n}\). In the counterpart of (B16)
bound the kernel absolutely by
\[
            C R(1+c R a_w |T_q(x)-T_q(y)|)^{-4}.
\]
Group \(a_w\) into its \(O(n+1)\) dyadic ranges at fixed \(n\).
In each range replace \(a_w\) by a comparable constant \(D\) and use
\(\nu[w]\le C D e^{-\delta n}\). Drop the range restriction on
\(q\) and apply (B10) by summation on distance annuli. The kernel
integral costs \(O(1/D)\). Thus all \(n\ge m\) together cost at most
\(C(m+1)e^{-\delta m}\).

For \(n<m\) choose \(\zeta<0.005\). The freezing error in §7 there
uses only \(\nu[w]\le1\), so remains \(O(R^{-0.13})\) per depth.
The subsequent frozen-band estimate used
\(\mu_S[w]/a_w\lesssim1\). In its place
\(\nu[w]/a_w\le 2^{2n}\le C R^{2\zeta}\).
The weighted \(L^2\) estimate and degree estimate hold for the actual
law by [bridges §§1,5](bridges.md). Since \(w\) is fixed after
conditioning on the history prefix at that step, no continuity of
the extra future weights is needed. Thus the frozen cost per depth is
\(O(R^{-0.08\gamma+2\eta+2\zeta})\) with \(\gamma\) from (B7).
Take \(0<\eta,\zeta<0.01\gamma\). All these exponents are strictly
negative even after absorbing the logarithmic number of short depths.
This proves (FC10).

Denote by \(M_R(p)\) the supremum over \(a\) of the square root
of the inner integral in (FC10) with \(H=g_a^\nu\).
These functions again satisfy the suffix increment estimate
\(O(0.52^j)\), now directly by their explicit formula. Exactly
as in (FC4), applying (FC10) to the differences gives
\[
                         \int M_R^2 d\nu\le C R^{-b}.             \tag{FC11}
\]
The same estimate holds for any fixed enlarged annular cutoff,
changing constants. This works for arbitrary real \(R\ge2\) by
the same argument.

### 4.2. Uniform \(L^1\) transfer

Let \(\Phi\) be a Schwartz function with smooth Fourier transform
equal to one near zero and supported in \([-2,2]\).
Use \(\Omega_t=\Phi_t-\Phi_{2t}\), in the same dilation convention
as before, so its Fourier support is in a fixed annulus at \(1/t\).
For \(d\asymp1/R\) with fixed comparison constants and any
initial input word \(a\), one has
\[
 \|\Omega_d*(T_p)_*(g_a^\nu\nu)\|_1
                  \le C(M_R(p)+R^{-b_1})                        \tag{FC12}
\]
for some \(b_1>0\), enlarging the cutoff in (FC11) as needed.

Indeed the discarded mass has \(L^1\) cost \(O(e^{-cm})\) after
convolution. For the retained mass use Plancherel and Cauchy–Schwarz
on \([-1,2]\) and the Schwartz bound outside this interval, since
the source is supported in \([0,1]\).

Fix an arbitrary initial chart \(q\). Stop at \(u=t^{2/3}\) as in §2,
and set \(R=t^{-1/3}\), so \(d=t/W_w(q)\asymp1/R\).
Apply (FC12) with input word \(aw\) and \(p\in[\bar w]\).
Replacing \(T_p\) by \(T_{\bar w q}\) now costs at most
\(Ct^{0.6}\|\Omega_d'\|_1\le C t^{0.6-1/3}\).
Average over \([\bar w]\) with normalized \(\nu\). Returning to the
original piece costs just its probability \(b_w\asymp\nu[w]=\nu[\bar w]\)
in \(L^1\). By the triangle inequality and bounded reversed overlap,
\[
 \|\Omega_t*(T_q)_*(g_a^\nu\nu)\|_1
       \le C\left(\int M_R d\nu+R^{-b_1}+t^{0.6-1/3}\right)
       \le C t^{b_2}                                             \tag{FC13}
\]
for some \(b_2>0\) by (FC11). All constants are uniform over \(a,q\).
Sum over dyadic scales. The smoothed densities are \(L^1\)-Cauchy
and their distributional limit is the given projected law. This
proves absolute continuity.

### 4.3. The exact range of integrability

Set \(B(p)=P(\psi+(p-1)(\psi-\phi))\). Its derivative at one
is \(\chi-h<0\). For any \(p>1\) with \(B(p)<0\), choose \(p'>p\)
with \(B(p')<0\). The uniform positive-order spectrum
[intervals (4)](intervals.md) gives for
\(\sigma=(T_q)_*(g_a^\nu\nu)\) at mesh \(t\)
\[
                          \sum_I \sigma(I)^{p'}=t^{p'-1+o(1)}
\]
uniformly, using the two-sided bounded density of the change of input.

On each mesh cell \(|\Omega_t*\sigma|\) is bounded by \(C/t\) times
the discrete convolution of the cell masses with the summable kernel
\((1+|j|)^{-3}\). Thus \(\|\Omega_t*\sigma\|_{p'}\le Ct^{-o(1)}\).
Interpolating with (FC13) gives
\[
                        \|\Omega_t*\sigma\|_p\le C t^{b_p}
                 \quad\text{for some }b_p>0 .
\]
The dyadic telescoping series converges in \(L^p\). In fact for
\(0<s'<\min(1,b_p)\) it converges in \(W^{s',p}\). To see this,
each term has derivative norm at most \(C t^{-1}\) times its
\(L^p\) norm, by convolving with a smooth Fourier cutoff equal
to one on its band. The translation difference norm is therefore
bounded by \(C t^{b_p}\min(1,|l|/t)\) at shift \(l\), giving
fractional seminorm \(O(t^{b_p-s'})\) by integration.
This also works at \(p=1\) directly from (FC13).

Conversely, when \(B(p)>0\) the symbolic order-\(p\) dimension in
[intervals (4)](intervals.md) is below one, incompatible with
\(L^p\) by Jensen. At equality [the endpoint concentration theorem](review-intervals.md)
excludes \(L^p\), since \(h>\chi\) forces \(S>1\).
This proves (FC9). Some \(p>1\) is always available in this regime.
By uniform \(L^p\) control over all continuations, the density-point
proof of §3 applies with Hölder's inequality in place of Cauchy–Schwarz.
Thus projected laws are equivalent to length restricted to their supports.

Finally, at \(h<\chi\) the singularity follows from the exact dimension
[January (D1)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
At equality, [the January critical theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md)
gives positive variance, and [posterior (P3)](posterior.md) gives
unbounded positive excursions of
\(\log(\nu[Z_n]/W_{Z_n}(q))=S_n(\psi-\phi)+O(1)\) almost surely.
The ball of radius \(W_{Z_n}(q)\) through the sampled point contains
the sampled cylinder. Thus the upper length density is infinite
almost everywhere for the sampled law, excluding any absolutely
continuous part. The same holds under the equivalent continuation laws.

### 4.4. Exact conditional information in the supercritical sign law

In the region \(h>\chi\), apply the proof of (FC8) with \(\nu\)
instead of \(\mu_S\). Use the uniform positive \(L^p\) gain
from (FC9), so for a sample from a normalized density \(f\) the
upper tail \(\Pr\{f(X)>L\}\) is \(O(L^{1-p})\).
A sufficiently high polynomial threshold gives, for every fixed
initial chart \(q\) and a sampled \(z\sim\nu\) with \(y=T_q(z)\),
\[
     -\log \nu_{q,y}[Z_n]= -S_n(\psi-\phi)(z)+O(\log n)
                                    \quad\text{almost surely}.   \tag{FC14}
\]
Here \(\nu_{q,y}\) denotes disintegration of the actual one-sided
stationary input by that chart. In particular the information rate
is \(h-\chi\), and the centered information divided by \(\sqrt n\)
has the ordinary Gaussian limit with the asymptotic variance of
\(\psi-\phi\), allowing zero variance. This last distributional
statement samples the output as well as the input.

## 5. Independent check of the critical posterior arguments

I find the claims in [posterior](posterior.md) sound relative to the
January estimates and (B10). The following are the points where
quantifiers or conditioning matter.

1. In P1 the tilted lower tail is
   \(\exp[-((1-\eta/4)^2+o(1))\log\log l]\).
   On \(l_i\sim i^i\) this is a divergent sequence, including
   the additional \(\log i\) factor inside \(\log l_i\).
   The gaps of \(i\) digits suffice for relative mixing after fixed
   padding. Since the excursions occur almost surely along that
   subsequence, every fixed positive posterior-overlap event inherits
   them. The passage to probabilities \(i^{-2}\) infinitely often
   follows by the first Borel–Cantelli implication. The logarithmic
   triple in the gauge is consistent with \(L_j=j\log 2\).

2. In P2 the cost upper bound uses uniformization **conditional on
   both the cell and the finite label**. Then the new coordinate is
   independent of the label given the larger cell. For the two shifted
   uniform mixtures with the same mean shift the interior distribution
   functions agree. The monotone coupling moves at most the boundary
   fraction, by at most twice the maximal translation there.
   The displacement error on unmatched descendants after division by
   \(t^2\) is \(O(2^{2h})\) times the total variation cost; \(h\)
   is fixed as the logarithmic average tends to infinity.
   Quantization and the two other limits can then be taken separately.
   The reverse implication of the saturation criterion uses the sign of
   the recovered innovation and iterates on countably many shifts.

3. In P3 the stationary p-history may be coupled with the sampled
   code because its latter marginal is \(\nu\). For each split depth
   one drops a width-bin condition **after** using its two endpoints
   in opposite directions in the mass and radius bounds. The shifted
   history has the correct law for (B10), with both future measures
   uniformly dominated as claimed. For the passage from coarse to
   exact posteriors the two ratio bounds use the joint law of the
   sampled discrete variable and both observations. There is no need
   to assert pointwise monotonicity of sampled posterior mass.

   The successful runs use disjoint forward tests with a conditional
   lower bound from Gibbs comparison. Their depth ratio grows like a
   positive power of \(\log m\), enough to dominate the iterated log
   loss in (P5) when \(\eta<\gamma/2\).

4. For P4, after a discrepancy the normalized charts disagree at the
   first reversed digit, even if the two initial charts differ. Within
   an agreement run the lower bound degrades exponentially in the
   elapsed part. The terminal replacement error decays exponentially
   in the untested part. Restricting to the first small fraction of
   each run leaves a fixed-depth forbidden word. Conditional
   multiplication applies because the tested disagreement pattern is
   deterministic and the alphabet binary.

5. In P5 the posterior list must only succeed infinitely often.
   The summable design error enforces agreement on the first half
   eventually at every nonempty list, which suffices for stabilization.
   In the countable-chart version the explicit compact-fiber check is
   necessary to keep arbitrary versions at null outputs from supplying
   spurious competitors. The exponential rate in (P8) absorbs the
   expanded list of charts, and the common-run proof with the fixed
   initial agreement length added rules out equal readings for the
   same sampled code under two distinct prescribed charts.

The all-chart results above concern length, regularity and the
supercritical posterior. The borderline measurable inverse of the
original scalar is a separate issue. Likewise uniform lower local
length (FC7) by itself does not give interior.

## 6. Below the entropy threshold the inverse splits into regular pieces

Suppose \(h<\chi\) for the actual stationary sign law. At every
prescribed chart \(q\), including the empty one, there are countably
many compact sets covering a full input measure set on each of which
\(T_q\) is one-to-one and
\[
  c(1+j)^{-A}W_{z|_j}(q)\ \le\
        |T_q(z)-T_q(z')|\ \le\ W_{z|_j}(q),
       \qquad j=|z\wedge z'|,\quad z\ne z'.                       \tag{FC15}
\]
Here \(A<\infty\) depends on the fixed parameter. In particular one
can use every inverse Hölder exponent strictly below \(1/\chi\)
in the metric \(e^{-|z\wedge z'|}\) after a further countable compact
decomposition. The posterior is almost surely purely atomic. Moreover
uniformly in \(q\),
\[
          H_\nu(z\mid T_q(z),Z_m)\le C e^{-cm}.                  \tag{FC16}
\]
Entropy of the infinite sequence means the increasing limit over
all finite prefixes. This does not assume or assert uniqueness between
different pieces.

**A comparison after a prefix.** For all \(p,q\) and all words \(w\)
of length \(j\), the two restriction charts satisfy
\[
             \|T_{\bar w p}-T_{\bar w q}\|_\infty
                                      \le C\,0.52^j.
\]
This is enough for the argument; no second-exponent comparison is
needed. Fix \(0<4\eta<\chi-h\). Given depth \(j\), choose a test
length \(l=l_j\to\infty\) with
\[
        0.52^j\le b_j=\exp(-(\chi-2\eta)l).
\]
Call a continuation admissible at this depth if its first \(l\)
symbols have \(\nu\)-mass at least \(e^{-(h+\eta)l}\) and normalized
hull width at most \(b_j\) in all starting charts.
The probability of inadmissibility at any prescribed shift is
\(O(e^{-c_0 l})\), by the pressure deviation estimate applied to
\(\psi,\phi\) and uniform width comparison.

Call a sample \(z\) bad at depth \(j\) if **some** \(x\) first
differing there, with \(\sigma^j x\) admissible, satisfies
\[
              |T_q(z)-T_q(x)|<b_j W_{z|_j}(q).                    \tag{FC17}
\]
Couple \(z\) to its stationary infinite history \(p\), and write
\(p_j=\overline{z|_j}p\). By the restriction identity and forgetting,
the normalized outputs of the two continuations in chart \(p_j\)
are within \(C b_j\). Every continuation in the competitor's test
cylinder then has opposite first sign to the sampled continuation and
is within \((C+1)b_j\) of its reading. The \(\nu\)-mass of these
opposite-sign candidates is at least \(e^{-(h+\eta)l}\).
By stationarity and (B10) its expectation, meaning the expectation
of the **whole** opposite-sign mass in that ball, is \(O(b_j)\).
Thus
\[
        \Pr\{\text{bad at }j\}\le C e^{-(\chi-h-3\eta)l_j}.        \tag{FC18}
\]
The constants do not depend on the initial chart.

Take \(l_j=\lceil L\log(2+j)\rceil\) with \(L\) large.
Both exceptional estimates are summable. The sets requiring sampled
admissibility and absence of (FC17) for every \(j\ge J\) are compact:
admissibility is a finite-word test and the strict bad condition is
open as a union over competitors in finitely specified cylinders.
Their increasing union has full measure. Intersect each with every
length-\(J\) cylinder. For any two distinct codes in one piece the
second is admissible at the split and hence the first cannot be too
close to it. This proves (FC15). For any \(\eta'>0\) exhaust also
by the closed eventual bounds \(W_{z|_j}(q)\ge e^{-(\chi+\eta')j}\),
which hold almost surely by ergodicity. The desired Hölder bounds
follow, absorbing the polynomial loss in any strict exponent slack.

For (FC16), instead use \(l_j=\lfloor c_1 j\rfloor\) with
\(c_1>0\) sufficiently small. Given the exact output and the
first \(j\) signs, list the possible next signs with an admissible
continuation realizing the given output. This is a Borel test of
compact images. Except on an event of probability \(O(e^{-c_2 j})\)
the list is the singleton true sign by the two estimates. Binary
conditional entropy is at most the binary entropy of the resulting
decoder's error, by conditioning on its correctness indicator.
Sum the chain rule over \(j\ge m\), decreasing the exponential rate
to absorb the polynomial factor. The countable compact decomposition
also directly gives atomicity, since every fiber has at most one
point in each piece of a full-measure set.

The near-collision test has a finite-resolution version. For any
\(0<a<1/\chi\), a grid of mesh \(e^{-s}\), and a given prefix length
\(m\le\lfloor as\rfloor\), one can recover the first \(\lfloor as\rfloor\)
signs with error bounded by
\[
                         C_a(e^{-c_a m}+e^{-c_a s})               \tag{FC19}
\]
when that length-\(m\) prefix is supplied. Indeed use the linear
choice \(l_j=\lfloor c_1j\rfloor\) with
\(\chi+\eta'+c_1(\chi-2\eta)<1/a\) for small \(\eta',c_1>0\).
Except with probability \(O(e^{-c_a s})\) one has
\(e^{-s}< b_jW_{Z_j}(q)\) for all \(m\le j<\lfloor as\rfloor\).
For sufficiently small \(j/s\) this is deterministic by the minimum
width ratio, and elsewhere follows from the exponential width bound
and a union estimate. Test admissible signs using the entire closed
sampled cell in place of the exact output, advancing on each unique
choice. Any first failure on this width event requires sampled
inadmissibility or (FC17). Summation gives (FC19), after increasing
constants to cover bounded depths.

## 7. The two noncritical finite-resolution laws

Let \(Y_L\) be the sampled grid cell of mesh \(e^{-L}\) in any
prescribed chart, allowing arbitrary translation. Use the actual
one-sided sign law. Let \(\tau\) be first depth with
\(W_{Z_\tau}(q)\le e^{-L}\). Uniformly in the chart, grid translation
and deterministic depth \(k\),
\[
 H(Z_k\mid Y_L)=
 \begin{cases}
 h\,\mathbb E (k-\tau)_++O(\log(2+L)),& h<\chi,\\
 hk-\mathbb E\min\{L,-\log W_{Z_k}(q)\}+O(1),&h>\chi .
 \end{cases}                                                     \tag{FC20}
\]
This yields [January (C11)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md)
off criticality at every weak cosine parameter. Indeed if \(N=L/\chi\)
and \(k=N+u\sqrt N+o(\sqrt N)\), the right side in both cases is
\[
     (h-\chi)_+ k+
       \sqrt N\min(1,h/\chi)\,\mathbb E(\chi u-Z)_++o(\sqrt N),
\]
with \(Z\) the Gaussian limit of the normalized sums of \(\phi+\chi\).
Use January (C12) in the first case and the ordinary centered sum
limit with bounded second moments in the second.

For \(h>\chi\), a uniform \(L^p\) bound for some \(p>1\) gives
\(H(Y_L)=L+O(1)\). The lower estimate follows by Jensen on cells
and the order-\(p\) entropy bound, the upper by counting cells.
Condition on \(Z_k\) and apply the identical estimate in its normalized
chart and continuation law, with grid log resolution \(L+\log W_{Z_k}(q)\),
using only bounded entropy if this is negative. Since
\(H(Z_k)=hk+O(1)\) by Gibbs comparison, the entropy chain rule gives
the second line.

For \(h<\chi\) one has \(H(Z_\tau\mid Y_L)=O(\log(2+L))\).
Indeed \(\tau\) is between fixed positive multiples of \(L\) at large
\(L\). Use the test in (FC17) with a common
\(l=\lceil A\log L\rceil\) at all depths between \(C\log L\) and
\(\tau-C\log L\). Choose \(A\) sufficiently large for inadmissibility
and (FC18) over all \(O(L)\) possible depths to have union probability
\(O(L^{-3})\). Then choose \(C\) sufficiently large to ensure
\(0.52^j\le b_j\) and \(e^{-L}<b_jW_{Z_j}(q)\) throughout this range.
The second inequality uses
\(W_{Z_\tau}(q)\ge0.49e^{-L}\) and the uniform contraction through
the remaining \(C\log L\) signs. Given \(\tau\), the first and last
\(\lceil C\log L\rceil\) digits of its word and the cell, the same
cell decoder as in (FC19) recovers the word except with the indicated
error. The side information costs \(O(\log L)\) bits and the entropy
on failure costs at most \(O(L)\) times its probability plus one bit.
Since \(H(Y_L\mid Z_\tau)\le\log 2\) by the hull width, one can replace
\(Y_L\) by \(Z_\tau\) in (FC20) at the claimed cost.

Given a stopped word of depth \(j\), the remaining entropy of \(Z_k\)
is \(h(k-j)_++O(1)\) uniformly. For completeness a length-\(d\)
continuation has log probability \(S_d\psi+O(1)\) uniformly by the
Gibbs bound. The conditional means of \(\psi\circ\sigma^i\) differ
from its stationary mean by \(O(\theta^i)\) for some \(\theta<1\)
by the [relative mixing estimate](review-decoding.md), since the
conditioning fixes just the stopped word. Sum over the remaining
digits to finish the first line.

### Success in the subcritical law

For \(h<\chi\) and each fixed \(q\) define
\[
             B_q=\int \max_z\nu_{q,y}(\{z\})\,d(T_q)_*\nu(y).
\]
It is strictly positive by atomicity and equals one exactly in the
case of almost-sure inversion. If \(k\to\infty\) with
\(\limsup k/N<1\), the optimal success from the grid tends to
\(B_q\). If \(\liminf k/N>1\), success tends to zero.

Indeed the optimal success for the first \(m\) digits given the
exact output decreases to \(B_q\) by compactness of the binary
tree and dominated convergence. This gives the upper bound for
all \(k\ge m\). For fixed \(m\), grid success for the first \(m\)
digits tends to their exact success, since the finitely many
decision regions can be approximated by disjoint compact subsets
and sufficiently small grid cells cannot mix these. Apply (FC19)
after estimating \(Z_m\), then let \(m\to\infty\).

More generally put \(W_k=W_{Z_k}(q)\). For a sufficiently large
fixed \(A'\), on the event \(W_k\le e^{-L}k^{-A'}\) correct
decoding has probability \(o(1)\), meaning the joint probability
of this event and success. Indeed the prefix of depth
\(k-\lceil\log k\rceil\) then has width at most \(e^{-L}\).
Even if this prefix is given, there are at most two cells and
each suffix has conditional probability at most
\(C\,0.51^{\lceil\log k\rceil}\). Sum over eligible prefixes.
This proves the zero limit beyond the horizon by the width law.

Conversely on \(W_k\ge e^{-L}k^{A'}\), the error given \(Z_m\)
has joint probability \(O(m^{-c})\), for large fixed \(A'\).
Use the logarithmic lengths \(l_j\) of (FC15). The total failure
probability of their tests over \(j\ge m\) has this polynomial
tail by choosing the length coefficient sufficiently large.
Every intervening width then satisfies \(b_j W_{Z_j}(q)>e^{-L}\).

For \(k=N+u\sqrt N+o(\sqrt N)\), put \(F_L=\{W_k\ge e^{-L}k^{A'}\}\).
The two preceding tests in fact give the more precise formula
\[
  \Pr(\mathrm{optimal\ success})=
       \int\max_{z\in F_L}\nu_{q,y}(\{z\})\,d(T_q)_*\nu(y)+o(1),   \tag{FC21}
\]
with empty maximum zero. The intermediate band outside the wide
and narrow events has probability \(o(1)\) by the width central
limit theorem with positive variance. Thus
\[
 B_q\,\Pr\{Z>\chi u\}
 \le\liminf \Pr(\mathrm{optimal\ success})
 \le\limsup \Pr(\mathrm{optimal\ success})
 \le\min(B_q,\Pr\{Z>\chi u\}).
\]
In particular almost-sure inversion gives the exact Gaussian
transition whenever available.

Here are details of (FC21). Write \(m\) for a fixed initial depth.
For each proposed \(m\)-word \(v\), independently run the cell decoder
from \(v\), at each step requiring exactly one sign with an admissible
continuation in the closed cell. Mark this word if the run succeeds
through \(k\) and the resulting prefix has width at least
\(e^{-L}k^{A'}\). In the actual sampled \(m\)-word, outside an
event of probability \(O(m^{-c})\), the mark equals the indicator
of \(F_L\), and on a marked run the output is the true \(k\)-word.
Indeed on the good tests the actual next digit is always eligible,
even for a narrow sample until any first failure. For a wide sample
the tests forbid every alternative. These conclusions use only
admissibility and absence of (FC17) along the actual input.

Choose the marked word of greatest coarse posterior, defaulting
arbitrarily when there is none. The maximum of these marked posterior
weights changes by \(o(1)\) in expectation on replacing the coarse
posteriors by exact \(m\)-word posteriors, for fixed \(m\).
This follows by \(L^1\) approximation of each exact posterior
function by continuous functions. Replacing the marks by the
conditional test \(F_L\) inside those posterior masses costs at most
\(O(m^{-c})\) in expectation after summing over the words, by the
sampled-mark comparison above. The resulting maximum over \(m\)-words
is at least the maximum over atoms in (FC21). This proves the lower
bound after \(m\to\infty\).

For the upper bound discard the narrow and intermediate successes as
above and allow exact information for estimating the \(k\)-word on
\(F_L\). In any atomic probability on the shift the sum, over the
length-\(k\) cylinders, of their masses minus their largest atom tends
to zero. Indeed any finite list of distinct atoms separates eventually,
and can be chosen to carry arbitrarily high mass. This bounds the
difference between the maximum over cylinders and the maximum over
atoms on \(F_L\), and dominated convergence applies. Finally the
lower product bound follows also by choosing a fixed optimal exact
\(m\)-word rule, approximating it by grid decisions and using the
central limit theorem restricted to its fixed success event, as in
[January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md). Then use the
wide-event test and send \(m\to\infty\).
