# Uniform congestion, extremal fibers and the projected spectrum

Fix one sufficiently weak positive cosine strength and any parameter in
the window of [the January dimension theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
Use its normalized forecast charts \(T_p\), potentials \(\phi,\xi\) and
\(P(S\phi)=0\). In particular the conclusions about supercritical
disconnected charts require no parameter averaging. We use January's
theorem for **every stationary ergodic input**, including §8.

## 1. The sharp exponent for competing words

Write \(W_w(p)\) for the width of the scalar image of cylinder \([w]\).
Then \(W_w(p)\asymp\exp S_{|w|}\phi(z)\) on \([w]\), uniformly over
finite and infinite \(p\), with child ratios in \([1/3,2/3]\).
Stop each code the first time its width is at most \(t\). For an interval
\(J\) of length \(t\) let \(N_p(J,t)\) count stopped words whose **closed
hulls** meet \(J\). Then
\[
 \boxed{\quad \sup_{|J|=t}N_p(J,t)=t^{-(S-1)_++o(1)} . \quad}       \tag{1}
\]
The error is uniform in \(p\). If \(S>1\), after discarding words with
empirical law in any prescribed weak neighborhood of the equilibrium law
of \(S\phi\), the upper exponent is strictly smaller. Near-maximal
crowding forces nearly the same digit statistics even at exceptional
locations.

### Proof by local word counts

For any invariant two-sided binary law \(\nu\) put
\(\chi_\nu=-\int\phi\,d\nu\), \(h_\nu=h(\nu)\),
\(b_\nu=H_\nu(z_0\mid p,T_p(z))\), with \(p\) the reversed infinite past.
For its ergodic decomposition \(\kappa_\nu\), January (D16) and §8 give
\[
 b_\nu=\int(h_\omega-\chi_\omega)_+\,d\kappa_\nu(\omega).          \tag{2}
\]
Indeed the component is measurable from the past alone via backward
frequencies of every finite word. Also \(b_\nu\) is upper semicontinuous
on invariant laws. It is the infimum of the integrals of continuous
trial losses \(L_Q(p,z)=-\log Q_{z_0}(p,T_p(z))\) over positive continuous
two-symbol probability vectors \(Q\). Conditional relative entropy gives
one inequality. Mix the posterior with a small uniform part, approximate
in \(L^1\) by continuous vectors and clip to obtain equality.

Fix \(\eta>0\). There is a weak neighborhood of \(\nu\) on which the
following estimates hold for all large \(n\). Test each length-\(n\) word
by the invariant empirical law of its periodic extension. Using empirical
averages along any other extension changes this test by \(o(1)\) in weak
distance uniformly, by finite-window approximation.

* At most \(\exp(n(h_\nu+\eta))\) words pass the test.
* Among those with width at least \(t/3\) in a fixed initial chart,
  at most \(\exp(n(b_\nu+\eta))\) passing words have hulls meeting
  any one interval of length \(t\).
* On all passing words, the means of any prescribed finite list of
  continuous potentials differ from their \(\nu\)-means by less than
  \(\eta\), allowing arbitrary extensions.

For the first bound choose \(k\) with \(H_\nu(z_0\mid z_{-k}^{-1})\)
within \(\eta/4\) of \(h_\nu\), and smooth the finite transition vector
to be strictly positive at extra cost below \(\eta/4\). Its continuous
mean log loss stays below \(h_\nu+3\eta/4\) on a neighborhood. Predict
each word with these transitions and arbitrary initial padding. The
first \(k\) positions cost a bounded extra amount. Sum the trial word
probabilities to obtain the first bound.

For the second take \(Q\) with expected loss below \(b_\nu+\eta/2\),
and shrink the neighborhood as before. Predict from the center of \(J\)
and the known prefix, as in [January §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
At position \(j<n\) prepend the reversed observed prefix to a fixed
infinite history. Invert the **actual initial chart's** affine restriction
to that prefix at the center of \(J\), clipping to \([0,1]\).
For a counted word \(w\), every realized point of its hull lies within
\(t/2+W_w(p)\) of the center. After inversion the error is at most
\[
       \frac{t/2+W_w(p)}{W_{w|_j}(p)}\le \tfrac52(2/3)^{n-j}.
\]
The initial chart, trial padding and comparison extension after this
prefix give histories agreeing for \(j\) digits. Uniform forgetting of
charts and continuity of the log trial vector give total discrepancy
\(o(n)\) in cumulative loss uniformly in \(p,J,t,w\). Trial word
probabilities for this one center sum to one. The third estimate follows
from continuity.

Take finitely many neighborhoods covering the compact invariant-law
space. On stopped words \(\log(1/t)=n(\chi_\nu+O(\eta))+O(1)\) in each
neighborhood, and there are \(O(1+\log(1/t))\) possible depths.
By (2) and the pressure inequality \(h_\omega\le S\chi_\omega\),
\(b_\nu\le(S-1)_+\chi_\nu\). At \(S>1\) equality requires every component
to be the unique equilibrium law of \(S\phi\). Upper semicontinuity gives
a strict gap on the compact complement of each neighborhood of this law,
which one can cover separately. This proves the upper assertions of (1)
after sending \(\eta\) to zero. For the lower bound the Gibbs law of
\(S\phi\) gives each stopped word mass comparable to \(t^S\), hence
there are \(\asymp t^{-S}\) such words. Distribute their endpoints among
\(O(1/t)\) grid cells and also use the trivial lower bound one.

## 2. A sharp Assouad bound on every exact fiber

Consider three symbolic ultrametrics with cylinder scales \(e^{-n}\),
\(W_w(p)\), and \(\exp S_n\xi\), respectively. For the last use the
supremum on \([w]\), equivalent by bounded distortion.
Let \(\Lambda=1,-\phi,-\xi\), respectively, be the corresponding costs.
Put
\[
  D_\Lambda=\max\left(0,\sup_{\omega\ {\rm ergodic}}
          \frac{h_\omega-\chi_\omega}{\int\Lambda\,d\omega}\right).
\]
Equivalently this is the nonnegative part of the root of
\(P(\phi-D\Lambda)=0\). The answers are \(P(\phi)_+\), \((S-1)_+\),
and the nonnegative part of the root of \(P(\phi+u\xi)=0\).
Then
\[
       \dim_A\{z:T_p(z)=y\}\le D_\Lambda                           \tag{3}
\]
for **all** \(p,y\), with sharpness already in Hausdorff dimension
over the family. The third bound holds also for the actual predictive
states on each such fiber.

For an exact target the trial proof needs no minimum width, since the
inverted observation has zero error on each realized prefix. Stop by
the chosen metric at scale \(t\). Use \(b_\nu\le D_\Lambda\int\Lambda\,d\nu\)
from (2) to get an upper bound \(t^{-D_\Lambda-o(1)}\) on occupied
cylinders, uniformly in chart and target. Restart in any cylinder of
scale comparable to \(R\), using the normalized restriction and rescaled
observation. Bounded distortion compares descendant scales relative to
this cylinder to fresh scales. With \(t\asymp r/R\) this gives the
Assouad bound since balls are cylinders up to their boundary convention.
On fibers within a fixed newest-sign cylinder the third metric is
bi-Lipschitz equivalent to state distance by January (D3).
Take the finite union over the two signs.

For sharpness when \(D_\Lambda>0\) sample the equilibrium law of
\(\phi-D_\Lambda\Lambda\). Its typical conditional measures given
infinite past and scalar value have cylinder information rate
\(h-\chi=D_\Lambda\int\Lambda\) by January (D5), (D16).
The metric scale law gives exact conditional dimension \(D_\Lambda\)
for almost every such pair. When the bound is zero any nonempty fiber
attains it.

## 3. The full positive-order spectrum of any projected Gibbs law

Let \(\mu\) be Gibbs for any Hölder potential \(\psi\) normalized by
\(P(\psi)=0\). For grid cells \(I\) of size \(t\) on the line put
\(Z_p(q,t)=\sum_I ((T_p)_*\mu(I))^q\), with the power applied to each
cell mass. Set \(D_q=\lim\log Z_p(q,t)/((q-1)\log t)\). For \(q>1\),
\[
 \boxed{\displaystyle D_q=\min(1,d_q),\qquad
       P(q\psi-(q-1)d_q\phi)=0 .}                                \tag{4}
\]
For \(0<q<1\),
\[
 \boxed{\displaystyle D_q=\sup_{\nu\ {\rm invariant}}
 \frac{q(h_\nu+\int\psi\,d\nu)+(1-q)\min(h_\nu,\chi_\nu)}
      {(1-q)\chi_\nu}.}                                         \tag{5}
\]
Both limits hold uniformly over the initial chart. At \(q=1\) the
information dimension in each chart is \(\min(1,h_\mu/\chi_\mu)\)
by exact dimensionality and bounded support. To see this directly,
typical masses of grid cells have the same exponent as centered balls
by the neighboring-cell summability argument on dyadic scales.
Normalized cell log losses are uniformly integrable by the grid count.
Bounded overlap compares intermediate meshes. The order-zero occupied
cell exponent is \(\min(1,S)\) by stopped counts and January's set
dimension. Uniformity at order zero also follows from (1).

**Upper bounds on the growth of \(Z_p\).** Group stopped words by
depth and the finitely many neighborhoods in §1, assigning each to
one such group. In a group with center \(\nu\) write \(h=h_\nu\),
\(b=b_\nu\), \(\chi=\chi_\nu\), and \(m=\int\psi\,d\nu\).
Up to factors \(\exp(O(\eta n)+O(1))\) each word has mass \(e^{nm}\),
the group has at most \(e^{nh}\) words and each cell meets at most
\(e^{nb}\) hulls. Each hull meets at most three cells.
For \(q>1\) the sum of powers for this group is bounded by the group
mass times the maximal cell mass to power \(q-1\), thus by
\[
                   \exp n[h+(q-1)b+qm+O_q(\eta)]
\]
up to a constant. The exponent before error is an average of its
ergodic-component counterparts by (2) and affinity of entropy. On
components with \(h>\chi\) it is \(q(h+m)-(q-1)\chi\le-(q-1)\chi\).
On the others pressure gives \(h+qm\le-(q-1)d_q\chi\).
Consequently the group exponent is at most
\(-(q-1)\min(1,d_q)\chi+O_q(\eta)\).

For \(0<q<1\) apply concavity to the group mass spread over at most
\(\exp n[\min(h,\chi)+O(\eta)]\) cells, up to constants. This yields
the numerator of (5) as the exponent before error. In both arguments
the logarithmic number of groups costs only a subpower when recombining
the estimates. Send \(\eta\) to zero.

**Matching bounds.** For \(q>1\), the ambient grid gives
\(Z_p\gtrsim t^{q-1}\). Each stopped word splits across at most three
cells and merging masses increases the power sum. Thus
\(Z_p\gtrsim_q\sum_w\mu[w]^q\asymp t^{(q-1)d_q}\) by Gibbs comparison
with the pressure-zero potential in (4).

For \(0<q<1\) first take an ergodic \(\nu\). At least half its mass lies,
for sufficiently small \(t\), in stopped words whose empirical laws are
in the chosen neighborhood and whose \(\nu\)-masses are at most
\(\exp(-n(h-\eta))\). This follows from the ergodic and entropy theorems
uniformly for all sufficiently large depths on one set of mass above
one half, independently of chart. Keep a single depth with at least an
inverse logarithmic fraction of this mass. Its selected words therefore
number at least \(\exp n[h-O(\eta)]\) at sufficiently small \(t\).
Their total Gibbs mass is at least \(\exp n[h+m-O(\eta)]\), while the
maximal cell mass of this selected submeasure is at most
\(\exp n[b+m+O(\eta)]\). Multiply total mass by this upper bound to
power \(q-1<0\) to obtain a lower bound for \(Z_p\).
Since \(h-b=\min(h,\chi)\) for ergodic \(\nu\), this proves the desired
bound.

Ergodic laws approximate every invariant law here in both weak distance
and entropy. Concatenate independent length-\(k\) blocks distributed as
its \(k\)-block marginal and randomize the origin uniformly modulo \(k\).
This process is ergodic because the \(k\)-step shift is ergodic in each
phase and the shift cycles phases. Boundary frequencies vanish as
\(k\to\infty\) and entropies are \(H_\nu(Z_k)/k\).
This proves (5).

## 4. What positive-order saturation misses in the disconnected regime

Take \(S>1\) and \(\rho<\rho_U\). Write \(\sigma_p\) for the projected
Gibbs law of \(S\phi\). Then \(D_q=1\) at **every** positive order,
by (4)–(5) and the information dimension formula. Nevertheless
\[
 \inf_{y\in K_p}\sigma_p(B(y,t))\asymp t^S,\qquad
 \sup_{y\in K_p}\sigma_p(B(y,t))=t^{1+o(1)}.                     \tag{6}
\]
Moreover there is a compact set \(E_p\) of singleton components of
dimension \(D\ge 1-O(\epsilon^4)\) where the first estimate holds
pointwise, with uniform constants. In particular the measure has
**no density of bounded variation**. Any density \(f\) on the line
in the fractional Sobolev space \(W^{s,q}(\mathbb R)\), \(0<s<1\),
\(1\le q<\infty\), necessarily satisfies
\[
                        s\le S-1+(1-D)/q .                        \tag{7}
\]
Here \(D=\dim_H E_p\). For Hölder densities the exponent cannot exceed
\(S-1\). The upper bounds in (7) are \(O(\epsilon^4)\), using the
uniform relative gap estimate to get \(S-1=O(\epsilon^4)\) by summing
child widths and using the uniform contraction. The statements hold
individually for finite and infinite histories. The earlier \(L^2\) theorem
for almost every parameter thus leaves little room for differentiability.

**Proof.** The largest-mass estimate in (6) follows from (1), since
each stopped cylinder has mass \(\asymp t^S\), and at least one ball
has mass of order \(t\) or more. Every support point has a stopped
cylinder in its ball, proving the opposite extremal lower bound.

Use the [protected bounded-run set](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/interior.md)
of §§1–2 there for \(E_p\). For clarity, if \(\Gamma\) is the uniform
maximal relative overlap and \(\alpha=1/2-O(\epsilon^2)\) a lower bound
on child ratios, let \(K\) be maximal with
\(\alpha^{K+2}>2\Gamma\). Keep all runs strictly shorter than \(K\).
The separation calculation in that proof bounds the distance from a
protected point to **any** code diverging after a word \(w\) below by
\(c W_w(p)\), \(c=\alpha^{K+2}-\Gamma>0\). Indeed after the divergent
sign the protected code leaves the opposite endpoint within \(K\)
steps. Hence a ball of radius \(t\) sees only the cylinder at first
width \(\le t/c\) through that point. This gives the desired upper
mass \(O(t^S)\). The restricted dimension estimate in the cited proof
uses only these width and overlap bounds and applies unchanged to
infinite histories.

We record why each such ball also contains a true hole of length
\(\ge c' t\), with constants allowed to depend on this fixed experiment.
Copy the protected code through its first width at most \(t\), between
\(t/3\) and \(t\). If the final run of copied symbols has length \(k\),
append opposite runs of lengths \(k+1,k+2,\ldots\) until a fixed threshold
length is reached. This threshold can be taken above \(K\) and large
enough to ensure a relative gap uniformly bounded below by a positive
constant, since \(\rho<\rho_U\). Even when the history before the first
copied symbol extends a run, the bound on overlap only improves.
The protected-route proof there shows this final gap escapes every
other child of every ancestor. In detail the earlier comparisons use
\(\Gamma<\alpha^{K+2}\), and at a switch from a run of length \(j\)
to one of length \(j+1\) the relevant ancestor overlap is at most
\(C\epsilon^4 b^{j-1}<\alpha^{j+3}\), \(b=1/8+O(\epsilon^2)\).
The number of appended symbols is bounded for this experiment,
so the gap has length \(\gtrsim t\). The same construction with the
one-sign modification of the cited proof gives holes on both sides.
Thus the entire \(E_p\) consists of singleton components.

For \(D'<D\) pack at least \(t^{-D'}\) disjoint radius-\(t\) balls at
points of \(E_p\) for all sufficiently small \(t\), by Hausdorff
dimension. On each, any density has mass \(\gtrsim t^S\) and vanishes
almost everywhere on an interval of length \(\gtrsim t\).
The essential oscillation is at least \(c t^{S-1}\).
Summing over disjoint balls excludes bounded variation because
\(D>S-1\) at small strength. It also gives the Hölder obstruction
already on one ball. In the fractional seminorm double integral,
restrict one variable to the hole and the other to the ball. Jensen's
inequality and the diameter bound give a contribution at least
\[
     c\,t^{-1-sq}t\,t^{1-q}t^{Sq}=c\,t^{1+q(S-1-s)}
\]
per ball. Summing and sending \(D'\uparrow D\) proves (7).

These restrictions hold whether or not there are interval components
elsewhere. In particular a proof of interior by producing a globally
continuous density would have to respect this small Hölder threshold.
The existence of an interval in the disconnected positive-pressure
window remains open here.
