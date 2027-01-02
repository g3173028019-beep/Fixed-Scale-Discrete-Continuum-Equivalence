# Rank three, exceptional coincidences and the spherical inverse

Use the [Jacobi and perturbed-sensor chapter](universality.md),
abbreviated U. A genuine three-state sector exhibits a phenomenon
absent in its rank-four proof: exponential multiplicity can occur
at a **single full state**, even though the two update matrices
remain distinguishable. Nevertheless the critical recovery
theorem extends generically to this sector.

Sections 1–5 prove the rank-three result. Section 6 shows
that three hidden states are necessary and sufficient to
imitate the leading calibrated scalar-pair signatures of
every fixed sphere dimension. Sections 7–8 extend the
likelihood perturbation theorem to an infinite-band cone
and give matched signatures with different mixed-gap
placement dimensions.

Take the three-state Jacobi model in the basis \(1,f,e_2\) with
\[
 K=\operatorname{diag}(1,r,s),\quad
 J=\begin{pmatrix}0&1&0\\1&0&a\\0&a&0\end{pmatrix},\quad
 0<s<1/4,\quad 0<a^2<\min(3,1/(1-2s)).
\]
Here \(a>0\); it denotes the second link. Indeed use the
values \(0,\pm\sqrt{1+a^2}\) of \(f\) with masses
\(a^2/(1+a^2),1/(2(1+a^2)),1/(2(1+a^2))\).
Then \(e_2=(f^2-1)/a\), and the transition density relative
to these masses is \(1+r f(x)f(y)+s e_2(x)e_2(y)\).
Its potentially limiting opposite-sign entry is
\(1-r-(r-s)a^2>0\) near \(r=1/2\); the zero-to-nonzero
entries are \(1-s>0\). Thus all entries are positive and
the generator of the observed word span has dimension three
by the triangular Jacobi argument of U §7.
Keep \(s,a\) fixed and let \(r=r(\epsilon)\) be the local
critical branch \(h=\chi\). All estimates below are at small
positive strength, with constants allowed to depend on the
fixed model.

**Theorem R3.** On this branch, outside a set of strengths of
Hausdorff dimension zero, the signed scalar has an almost sure
inverse in every prescribed chart and the full arcsine
conclusion (U9) holds. The logarithmic estimate (U10) holds
at **every** sufficiently small positive strength.
At a sequence of strengths tending to zero the all-input
identity (U23) fails, and exponentially many full-state codes
coexist at one point. The latter fact does not decide the
arcsine law at these exceptional strengths.

We separate three arguments. A transverse estimate suffices
for the averaged sibling bound even in the presence of exact
state collisions. A moving-chart dimension argument reduces the
possible failure of (U23) to a state of zero information
dimension. Lastly, an inverse estimate for two words differing
at both ends excludes this entropy collapse outside the stated
exceptional set.

## 1. The switched endpoints and an actual resonance

Use the symmetric letters \(M_i=K^{1/2}(1+i\epsilon J)K^{1/2}\),
state \(V(x)=u_x\in\mathbb R^2\), and projective map \(L_i\)
as in U. The minor formulas (U11)–(U15) are unchanged, with
the third exterior power now one-dimensional,
\(\sigma=s/r<1/2\), and
\(C(w)=A(w)D(w)\) the small transverse width.
In particular their one-letter ratios tend to \(1/2,\sigma,s\)
for \(A,D,C\), respectively. In the double exterior the
relative transverse norm is \(r+O(\epsilon)<0.52\), directly
from the three eigenvalues \(r,s,rs\) in the plane action at
zero. The formulas for \(h,\chi,v\) in (U12) still hold with
second link \(a\). Thus the critical curve exists analytically,
\(r=1/2+\epsilon^2/2+O(\epsilon^4)\), and
\[
      v^2=\epsilon^4 V_0+O(\epsilon^6),\qquad
         V_0=\sum_{j\ge1}(3\cdot2^{-j}-a^2(2s)^j)^2>0 .
\]
Use \(v\) for the standard deviation per square root of time.
The stated chart and width estimates here and below concern
this actual three-state sensor, with no artificial fourth mode.

Let \(g_p=T_p(+-^\infty)-T_p(-+^\infty)\) denote the signed
relative child gap. One has uniformly in the history
\[
              g_p=-\tfrac12 V_0\epsilon^4+O(\epsilon^6).        \tag{R1}
\]
Indeed the switched states have the same even coordinate by
reflection. Their first-coordinate difference is \(O(\epsilon^5)\)
by the odd-coordinate elimination formula in U §3 at criticality.
As the difference is entirely horizontal, division by the
outer chord and the quotient derivative changes \(g_\varnothing\)
by a factor \(1+O(\epsilon^2)\) in every chart. To determine
the common coefficient use the pressure identity
\(P(\psi)=0,\ \int(\psi-\phi)d\nu=0\). The Hölder oscillation
of \(\psi-\phi\) is \(O(\epsilon^2)\), as is its norm after
centering. Taylor expansion of pressure thus gives
\(P(\phi)=v^2/2+O(\epsilon^6)\). On the other hand the sum of
the two child widths is \(1-g_p\) and the depth-\(m\) width
sum has exponential rate \(P(\phi)\) by bounded distortion.
Taking the minimum and maximum child sums gives (R1).
All expansions are analytic and even on a common neighborhood
at zero by the normalized contractions, so (R1) may also
be differentiated, with error \(O(\epsilon^5)\).
The scalar supports in all charts are full intervals by nesting.

A useful parameter estimate follows. For \(x,y\) starting
respectively with plus and minus, put
\(F(\epsilon)=T_\varnothing(x)-T_\varnothing(y)\).
For a fixed sufficiently small \(c>0\),
\[
 |F(\epsilon)|\le c\epsilon^4
          \quad\Longrightarrow\quad F'(\epsilon)\le-c\epsilon^3.
                                                                  \tag{R2}
\]
Write \(F=g_\varnothing+E_1+E_2\) with the two nonnegative
inward distances from the inner endpoints. In this test each is
\(O(\epsilon^4)\). A nonzero such distance is a product of
matching endpoint widths and a last normalized distance bounded
away from zero. The differentiated normalized charts and
child widths cost \(O(\epsilon)\) by even analyticity.
Thus \(|E_i'|\le C\epsilon E_i(1+|\log E_i|)\), and (R1)
proves (R2). On each compact strength interval inside this
weak range the sublevel sets at a sufficiently small constant
threshold are therefore intervals with a uniform inverse
Lipschitz bound. The same statement holds for the first
coordinate of \(V(x)-V(y)\) at a possibly smaller threshold:
it differs by multiplication by the positive outer chord.
The corresponding assertions for finite words with terminal
state held fixed anywhere in a common small invariant ball
hold once their lengths tend to infinity, by uniform \(C^1\)
convergence to any completion. For that convergence the
derivative of the forgotten terminal condition is bounded
by \(C n b^{n-1}\) for a fixed \(b<1\), by differentiating
the common contracting recursions on the compact interval.

**Exact resonances.** Set \(w_n=+ -^n\),
\(x_n=w_n^\infty\). At strengths
\(\epsilon=c_1 2^{-n/4}\), with \(c_1\) in a compact positive
range, (R1) gives
\[
 T_\varnothing(x_n)-\tfrac12
      =-\tfrac14 V_0\epsilon^4+2^{-n-2}+o(2^{-n}).
\]
Indeed the displacement from \(+-^\infty\) is the width of
\(w_n\), equal to \(2^{-n-1}(1+o(1))\), multiplied by
\(T_{\bar w_n}(x_n)=1/2+o(1)\). Thus there are strengths
\(\epsilon_n\sim V_0^{-1/4}2^{-n/4}\) with \(V(x_n)_1=0\).
Reflection then fixes the **entire** state. Both \(L_{w_n}\)
and \(L_{-w_n}\) fix it, so every infinite concatenation of
these words has this state by contraction.

Take independent fair block choices and randomize the phase
uniformly modulo \(n+1\). This stationary ergodic input has
entropy \(\log2/(n+1)<\chi_\omega\) for large \(n\) and a state
supported on a finite set (at most two internal states per
phase). The information in the scalar given the past is at
most the entropy of that finite state. The exact affine shift
of scalar fibers gives
\(m b_\omega=H(Z_m\mid p,T_p)=m h_\omega-O(1)\).
Thus \(b_\omega=h_\omega>0\), in direct contradiction to
the all-input formula (U23) at these strengths. In fact the
empty-chart root at that state has at least \(2^j\) compatible
prefixes of length \(j(n+1)\). In contrast to the rank-two
block identity of U §1, the two products cannot be identical:
their normalized plane columns have opposite leading transverse
coordinates by (U13). The state resonance alone implies no loss
of positive entropy under the actual stationary sign law.

## 2. Averaged contacts without pointwise state separation

All of U §4 through (U19) applies in rank three. Only the
first and second planes enter the directional test; there
is no use of (U16) in it. In particular the heavy-cell theorem
and its barrier argument give (U10) at every weak critical
strength, before any genericity assumption.

Write \(\beta_1=0.51\). After weakening the window, strips
containing the states of a length-\(n\) cylinder have length
\(O(\beta_1^n)\), thickness \(O(0.27^n)\), and direction
\(h_w=e_1+b_w\), by (U14). Strips from opposite first signs
are transverse at a fixed angle bounded below by \(c\epsilon\)
by (U13). For independent sign inputs \(x,y\), any chart \(p\)
and \(0<t_0\le d_0\le1\), we have
\[
 \Pr\{x_0\ne y_0,\ \|V(x)-V(y)\|\le d_0,\
           |T_p(x)-T_p(y)|\le t_0\}
                    \le C_\epsilon d_0^{1/4}t_0^{1-\eta}        \tag{R3}
\]
for arbitrarily small fixed \(\eta>0\) on shrinking the window.
Use \(n=\lceil0.6\log_2(1/d_0)\rceil\). Strip thickness is
\(O(d_0)\). There are at most \(C_\epsilon d_0^{-0.65}\)
relevant pairs of cylinders: on one side \(2^n\) choices,
on the other use the crude hull count of U §4 at the minimum
depth-\(n\) width to cover the interval of length
\(O_\epsilon(0.51^n)\). Indeed the ratio
\((0.51/0.49)^n\) costs exponent less than \(0.036\), and the
further exponent from the near-one word count can be made
less than \(0.01\). For a given pair, transversality confines
the first state to a set of diameter \(O_\epsilon(d_0)\), by
intersecting the strips enlarged by \(d_0\). Its probability
is at most \(C_\epsilon d_0^{1-\eta}\) by the chart interval
bound. Given the first input the other has probability at most
\(C_\epsilon t_0^{1-\eta}\). Multiply and sum, taking
\(\eta<0.05\). These estimates apply to bounded density changes.
For the two stopped-word laws of (Q30) at scale \(D\le d_0\)
they cost at most an additional factor \(C(1+D/t_0)\) by
the enlarged-cell bound in that proof.

To prove (U20) and the prescribed-continuation estimate (Q30),
run the signed annular proof (B11) at frequency \(R\).
Keep its history width \(D(w)\asymp R^{-0.9}\) and input boxes
of depth \(\lceil0.2\log_2R\rceil\). On pairs of boxes with
representative state distance at most \(2R^{-0.01}\) the actual
states are within \(3R^{-0.01}\). Integrate in frequency first,
using the absolute kernel majorant
\(C R(1+R|G_p(V(x))-G_p(V(y))|)^{-4}\).
The two scalar coordinates \(G_p,T_p\) are uniformly bi-Lipschitz
at this strength. The distance annuli through \(t_0\asymp R^{-0.01}\)
therefore cost \(O_\epsilon(R^{\eta-0.0025})\) by (R3).
Larger distances are negligible directly. Use
\(\eta<0.001\), decreasing it further if needed.

For the remaining near scalar pairs divide the corrected phase
\(\Phi(Z)=G(Z,V(x))-G(Z,V(y))\) at the representatives by
\(D_0=\|V(x)-V(y)\|>2R^{-0.01}\).
Its first two derivatives in \(Z\) are bounded uniformly after
this division, by the smooth rational expression on the state
ball. The near scalar test at the frozen history now gives
\(|\Phi|/D_0=o(1)\) since the boxes have diameter
\(O_\epsilon(0.51^{\lceil0.2\log_2R\rceil})\).
Thus the vertical state discrepancy has absolute value
\(\ge D_0/2\): the corrected quotient is \(u_1+O(\epsilon)\)
in \(C^1\). Its derivative in the angular direction \(h_w\)
of (U15) is, after subtracting the two inputs, their vertical
discrepancy plus \(O(\epsilon D_0)\). This gives (B6) directly
for the normalized pair at this history. The rescaled
conditional angular proof of (B9) applies by (U15),
now with effective frequency
\(R D(w)D_0\gtrsim R^{0.09}\).
The variation of the offset within each box in that proof
is estimated before division by \(D_0\), so the error remains
\(O_\epsilon(R^{-0.08})\). Thus the degree and \(L^2\) costs
of (B11) are absorbed after decreasing \(\eta\) relative to
the resulting angular power. Far scalar pairs are treated
unchanged.

This proves the signed annular bound and hence (U20).
For (Q30) use the same split on its high bands \(R\gtrsim D^{-1}\);
the tested range \(R\lesssim D^{-1-\gamma_1}\) guarantees
\(D\ll R^{-0.01}\) at large \(R\) for small \(\gamma_1\).
Both (R3) and the squared box estimates lose at most a factor
\(C(1+RD)\), absorbed by choosing \(\gamma_1\) smaller than
half the annular power. The low bands use (U20) and the
broad comparison just as in (Q30). This argument covers all
deterministic tail choices in that estimate.

## 3. Entropy when the state map may fail to be injective

Fix any ergodic stationary binary input \(\omega\) with entropy
\(h_\omega\); write \(\chi_1,\chi_2\) for its mean negative log
first and transverse contractions. These are near \(\log 2\)
and \(-\log s\), so \(\chi_2>2\chi_1\) uniformly for every
such law in our weak window. Suppress \(\omega\) in the notation
for entropy \(h\) in this section. For the stationary past \(p\)
and future \(z\) let
\[
  b=H(z_0\mid p,T_p(z)),\qquad
  b_V=H(z_0\mid p,V(z)),\qquad
  d=\frac{h-b}{\chi_1},\qquad
  f=\frac{b-b_V}{\chi_2}.
\]
State collisions mean that the subtraction of \(b_V\) cannot
be dropped in advance.

**Claim.** At every such parameter either \(b=(h-\chi_1)_+\),
or \(h=b=b_V>0\). In the latter case \(V(z)\) is determined
almost surely by the infinite past and its unconditional
state distribution has entropy \(o(n)\) at every exponential
mesh \(e^{-An}\), \(A>0\).

### Entropy and the scalar-fiber balls

The chain rule (D5) of
[the moving-chart proof](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md)
applies both to the scalar and to the full state. Indeed each
\(M_i\) is invertible, and after specifying a letter the state
uniquely gives the next state, just as the scalar gives the
next scalar in the updated chart. The corresponding log
probabilities of the sampled word of length \(n\) are
\(-nb+o(n)\) and \(-nb_V+o(n)\).
The scalar argument (D7) still gives exact scalar dimension
\(d\) conditional on almost every past.

On a given scalar fiber the state is on a line, since the
scalar is a projective quotient. For any specified word \(w\),
the map from the descendant state fiber back to the parent
state fiber is a fractional linear injection with distances
multiplied by factors between \(c C(w)\) and \(C' C(w)\).
For a direct check, the projective derivative on the full
state ball has determinant comparable in absolute value to
\[
        |\det M_w|/N_1(w)^3=A(w)C(w).
\]
The derivative in the normal quotient to the scalar level
lines is comparable to \(A(w)\), by the exact affine chart
restriction, the width bound \(W_w\asymp A(w)\), and the upper
and lower bounds on gradient norms of these charts. Divide
the area factor by the transverse-to-line factor, then integrate
on the line, using the fixed orientation of the projective
restriction. This calculation applies to all states on the
line inside the small ball, not just coded states.

Under the conditional law given \(p,T_p\), the state has
exact dimension \(f\). To see it, at the sampled state take
a centered ball of radius \(C_0 C(Z_n)\) on that line, where
\(C_0\) makes the ball contain all images of the suffix fiber
with the specified prefix. For each \(j<n\) pull its interval
back on the prefix \(Z_j\), restricting to the state ball
as necessary. The result contains the sampled state and
has length \(O(C(Z_n)/C(Z_j))\) by the preceding comparison.
At each step take the ratio of the mass of the interval
coming from the sampled next symbol to its total mass.
The usual differentiation bound here can be taken over
**all intervals containing the point**, because any finite
family of intervals on the line has a subfamily covering the
same union with multiplicity at most two. In particular the
supremum of minus log of this ratio has an exponential upper
tail as in (D7), by applying that covering argument to intervals
with small ratio. The differentiating ratio tends to the
probability of the letter given the full state and past.
Iterate as in (D7). The log of the original interval mass
is the sum of the log scalar-posterior branch probabilities
minus the sum of the log ratios, since the final pulled
interval contains the whole conditional fiber. The ratio
errors are \(o(n)\) by geometric shrinkage, dominated
differentiation and the ergodic argument of (D7).
Thus the mass has log \(-n(b-b_V)+o(n)\), proving the stated
dimension. Interpolation of radii uses the bounded one-step
ratios for \(C\).

### The planar dimension and spreading test

The state distribution given almost every \(p\) has exact
dimension \(d+f\). For the lower local dimension, condition
over the scalar coordinate. On sets exhausting the state measure
up to null sets one may impose the uniform upper ball bounds
of exponents \(d-\eta\) on the scalar and \(f-\eta\) on the
conditional line measures. The measure restricted to such
a set gives every radius-\(r\) state ball mass
\(O(r^{d+f-2\eta})\), by the Lipschitz scalar projection and
integration of the line estimates on the intersected slices.
Differentiate the restricted measures relative to the original
one and send \(\eta\) to zero.

For the reverse bound let \(r=e^{-L}\). Stop at transverse
and scalar depths \(k,n\), respectively, so
\(k/L\to1/\chi_2,\ n/L\to1/\chi_1\).
The test of (D7) requiring the sampled \(k\)-prefix and
scalar distance at most \(W_{Z_n}\) is contained in a state
ball of radius \(C r\), by (U14) and the nonzero directional
derivative of the scalar along \(h_{Z_k}\). Its mass has log
\(-nh+(n-k)b+o(L)\). To account for the missing multiplicity,
at a given sampled state apply these same tests to its
conditional codes. For almost every state and past, almost
all such codes satisfy the estimates just used and have
conditional \(k\)-prefix probability \(e^{-k b_V+o(L)}\).
At large \(L\) keep a set of these codes of conditional
probability at least one half satisfying the estimates within
fixed small errors. There are \(O(1+L)\) possible \(k\)'s,
so for a single \(k\) one obtains at least
\(\exp(L b_V/\chi_2-o(L))\) distinct such prefixes after
letting the tolerances decrease. Their tests are disjoint
in input and all project into the same \(C r\) state ball.
This gives lower mass exponent
\(-(h-b)/\chi_1-(b-b_V)/\chi_2\) in units of \(L\), as claimed.

For the moving-chart comparison, \(G_p\) on the state plane
is \((u_1+b_pu_2)/(1+A_pu_2)\) with the scalar coefficients
of U §3. For two histories use
\(t=(b_q-b_p)_2\), nonzero by (U13), and
\(D=(G_q-G_p)/t\). These functions are uniformly Lipschitz,
and their restrictions to a line \(G_p=y\) are uniformly
bi-Lipschitz by (U13): the numerator on this line is
\((1-y(A_q-A_p)/t)u_2\) divided by \(1+A_q u_2\).
Thus (D4) holds in the actual two-dimensional state, whether
or not the code is unique.

We explain carefully the substitute for (D10) when \(f>0\).
Consider the distribution \(\mu\) of the state on the sampled
fiber given \(p,T_p\). For a fixed dyadic scale \(r=2^{-j}\),
partition the inputs by their first prefixes with
\(C(w)\le c_0r\), where \(c_0\) is small. On the fiber each
prefix submeasure is supported in an interval of diameter
less than \(r/8\), with the descendant state metric scaled
by factors comparable to \(r\). For centers in this interval
where
\[
       \mu(B(v,2^{-l}r))>\tfrac14\mu(B(v,r))
\]
there are at most four disjoint small balls if \(l\ge3\).
Indeed every large ball contains the common ball of radius
\(r/2\) about a fixed point of the interval, and all the
small balls lie in it. Cover the failing centers by the
threefold enlargements of at most four such small balls.
Under the conditional prefix distribution their probability
is bounded by four times the largest descendant fiber mass
in a ball of radius \(C2^{-l}\). The latter mass refers to
the actual conditional state law given the updated past
and normalized scalar. This follows by the exact restriction
identity. It also supplies the same assertion for
\(u+D/L_0\) as in (D10), uniformly in \(q\ne p\) and the
translation: impose the centered test at the fixed smaller
and larger radii from the common bi-Lipschitz constants.

That maximal descendant ball mass has expectation tending
to zero under the stationary pair as \(l\to\infty\), since
almost every conditional law is nonatomic by \(f>0\).
In summing over \(j\le N\), each prefix depth occurs at most
a bounded number of times along a path, and the depths are
\(O(N)\). Thus the expected number of failed scales is
\(o_l(1)N\), by summing the maxima of the shifted conditional
laws and using stationarity. This avoids assuming stationarity
at a randomly chosen cut.

Use the arbitrary-input proof in January §8
[(D26a)–(D27)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
For the common history depth \(m\) there, all needed
resolutions \(n\) are between \(c m\) and \(C m\) by (U13).
The good set \(\mathcal E\) in that argument can be chosen
**separately at each \(m\)**. Impose its uniform entropy and
dimension tests on a fixed set of probability close to one.
Take \(l\) above large enough that, with probability at least
\(0.9\), the failures through \(Cm+O(1)\) are fewer than
\(\gamma c m/32\), by the expectation estimate and Markov,
where \(\gamma=(1-d)/2>0\) if \(d<1\).
Intersect these tests and take a compact subset of uniformly
positive probability. All the dimension tests now use the
unmarked state plane. There is no need to select the first
symbol or remember a sign on that plane. The estimate (D27)
uses only the fixed lower probability and uniform errors in
(D26a), so it still supplies the shared accessible mass
\(e^{-o(m)}\). If multiple codes project to one state, take
the pushforward of the selected **submeasure** instead of a
set of states. The cell retention step is unchanged by
using this submeasure in the numerator, and its normalized
conditional distribution on a selected scalar fiber has
likelihood bounded by \(e^{o(n)}\) against the unrestricted
conditional fiber. Thus the relative-entropy comparison of
descendant tests in that proof applies unchanged. Equality of
the symbolic truncations through \(K m\) gives the required
\(o(2^{-2n})\) approximation of the other projection by
uniform contraction.

With these changes the counts (D14)–(D15) hold, since all
their other inputs are the scalar and state dimensions and
the uniform (D4) estimate just verified. More explicitly, the
two projection counts on mesh \(2^{-2n}\) in a region of
diameter \(O(2^{-n})\) are at most \(2^{n(d+6\eta)}\),
while each translated set has at least \(2^{n(d-6\eta)}\)
bins. At \(d=0\) use the separated conditional line mass
at least \(2^{n(f-\eta)-o(n)}\) bins in the second projection.
For \(d>0\) the spreading test and the discretized sumset
theorem (D8)–(D9) exclude the counts by the choice (D11).
This is the same external sumset input as in U §5.
It follows that \(f=0\) or \(d=1\).

### Two transverse branches at a single state

If \(d=1\) we already have the desired value of \(b\).
Suppose \(f=0\), so \(b=b_V\), and assume \(b_V>0\).
If \(d>0\), for a positive set of pasts the state measure
gives positive mass to points where both first signs have
positive conditional probability given the state and past.
Fix such a past with the usual almost sure properties.
At almost every such point, for each sufficiently large \(n\)
there are at least \(e^{n(b_V-\eta)}\) typical length-\(n\)
prefixes **of each first sign** mapping to that state, by the
conditional prefix theorem for \(b_V\). Here typicality also
requires \(C(w)\le e^{-n(\chi_2-\eta)}\) and
\(\omega_p[w]\ge e^{-n(h+\eta)}\), so the entire candidate
list has at most \(e^{n(h+\eta)}\) words.

Intersect with a positive-measure set on which the state
distribution has the upper ball bound \(C r^{d-\eta}\);
this follows from the local dimension just proved.
A pair of opposite initial signs lies in two transverse
strips of width \(O(e^{-n(\chi_2-\eta)})\) by (U14) and
(U13). Their intersection has diameter at most a fixed
multiple of this width. Counting typical pairs and dividing
by the lower multiplicity at each point bounds the selected
mass in the limit by
\[
   C_\epsilon \exp n\left[
          2h-2b_V+4\eta-(\chi_2-\eta)(d-\eta)\right].
\]
For complete precision, apply the bound at each \(n\) to
the points with the indicated multiplicity and use Fatou,
since almost every selected point eventually has it.
The exponent at \(\eta=0\) is
\((2\chi_1-\chi_2)d<0\), a contradiction.
Thus failure of the desired identity implies \(d=f=0\)
and \(h=b=b_V>0\).

In this case \(I(Z_n;V\mid p)=n(h-b_V)=0\) in conditional
mutual information for every \(n\). Since \(V\) is a function
of the whole future, it must be determined by the past alone,
by conditional expectation on the increasing finite prefixes.
Moreover \(I(Z_n;V)\le I(Z_n;p)=H(Z_n)-nh=o(n)\).
Quantize the state plane at mesh \(e^{-An}\) for any fixed
\(A>0\). The state on a prefix of length \(C_A n\) meets
only boundedly many cells for sufficiently large \(C_A\),
by contraction. Hence
\[
                   H([V]_{e^{-An}})=o(n) .                    \tag{R4}
\]
Use the chain rule for this quantization and the same mutual
information bound at length \(\lceil C_A n\rceil\).
This finishes the claim, including the case \(h=0\) where
\(b=0\) directly.

## 4. Excluding state entropy collapse generically

We prove that (R4) with positive entropy and the state
determined by the past is possible only on a set of parameters
of Hausdorff dimension zero. Work on a compact interval of
positive strengths inside the weak range. Constants may now
depend on that interval.

**An inverse estimate for separated end digits.** Let \(u,v\)
be two words of the same length \(l\) differing both at their
first and at their last digit. For all sufficiently large \(l\)
and all \(z,z'\) in a common small invariant state ball,
\[
 \|(L_u(z)-L_v(z))-(L_u(z')-L_v(z'))\|
                         \ge c (0.49)^l \|z-z'\|.              \tag{R5}
\]
To see it, use the projective identity of (U14) as an operator
secant, including the error \(O(A(w)D(w))\) in \(C^1\)
of the state argument. This error bound follows from the
same compression estimate since the remainder operator is
linear before division by the bounded denominator. The two
leading columns \(h_u=e_1+b_u,\ h_v=e_1+b_v\) form a matrix
with least singular value at least \(c\epsilon\) by (U13).
The two secants of the input quotients have rows
\[
       \frac{h_{\bar w}-Q_{\bar w}(z')u_{\bar w}}
                       {1+\langle u_{\bar w},z\rangle},
                      \qquad w=u,v .
\]
Here \(h\) denotes the column direction of (U14).
These rows too have least singular value at least
\(c\epsilon\): their second coordinates before division
differ by at least \(c\epsilon\) by the last signs, the
correction there is \(O(\epsilon^2)\) on the fixed ball,
and their first coordinates are \(1+O(\epsilon)\).
Thus the leading matrix is the product of these two
well-conditioned matrices and
\(\operatorname{diag}(A(u),-A(v))\).
The remainder \(O(0.27^l)\) is negligible compared with
\(c\epsilon^2(0.49)^l\) on the compact strength interval.
This proves (R5).

On this interval the individual maps also have bounded inverse
Lipschitz constant \(C_0\), by their invertible projective
matrices, and uniformly bounded derivatives in strength.
Compositions have inverse Lipschitz bound \(C_0^l\),
uniform strength derivative bound by contraction, and
forward Lipschitz bound \(0.51^l\) on shrinking the weak window.
All statements can use one common state ball, since the maps
are uniformly small perturbations of fixed linear contractions.

**Four witnesses.** Fix a small \(\theta>0\), to be chosen
below, and put \(j=\lfloor\theta n\rfloor\).
For every fixed \(A>0\), an input as in the collapse alternative
supplies, for all sufficiently large \(n\), four words of length
\(n\) with these properties.

1. All four take some common terminal state \(z\) into a ball
   of radius \(C e^{-An}\).
2. The first two words differ within the first \(j\) signs.
3. The other two agree through \(n-4j\) signs, differ in the
   next \(j\) signs and differ also within the last \(j\) signs.

Repeated words between the two pairs are allowed. To prove
this, use the true conditional law given the infinite past
and the mesh cell of the terminal state \(V(\sigma^n x)\).
That cell has entropy \(o(n)\) by stationarity and (R4).
Under conditioning on the past and all digits through the
start of any of the three prescribed \(j\)-blocks, the
sampled conditional block probability has information
\(jh+o_{\Pr}(n)\). This follows by adding the stationary
one-letter information costs and applying the ergodic theorem.
Conditioning further on the terminal cell inflates the
probability by at most the reciprocal conditional cell mass,
whose logarithm has mean at most \(o(n)\). Thus the sampled
conditional block probabilities tend to zero in probability,
also when the conditioning retains only a shorter preceding
prefix together with the past and cell. For the latter claim,
a block value of conditional mass \(\ge\eta\) in the coarser
conditioning belongs to a list of size at most \(1/\eta\);
given the finer conditioning its chance is bounded by
\(1/\eta\) times any small threshold plus the probability of
exceeding that threshold in the finer test.

Consequently some sampled past and terminal cell have a
first-block alternative to the sampled word and, after
additionally fixing its first \(n-4j\) letters, a word
differing in **both** of the later tested blocks: exclude the
two matching events, each of conditional mass less than
\(1/4\). Choose representatives of the corresponding
positive-probability cylinders satisfying the full-measure
state identity from the past. Their starting state is
identical since the past is fixed, and their terminal states
are in the same small cell. Use the sampled terminal state
as \(z\) for all four; contraction gives item 1.

**Size of a parameter witness set.** Suppose the same four
words work at strengths \(\varepsilon,\varepsilon'\) on the compact interval,
with terminal states \(z,z'\). Remove the common initial segment
of the first pair. At each witness the two shortened maps on
its terminal point agree up to \(C_1^n e^{-An}\), by the
inverse bound. Each map now has length at least \(n-j\)
and their first signs differ. Comparing at the **same** \(z\)
instead of \(z'\) at strength \(\varepsilon'\) costs at most
\(2(0.51)^{n-j}\|z-z'\|\). Apply (R2) in its finite-word
form to the scalar discrepancy at fixed \(z\). For \(A\)
large, both values are in the uniform small interval where
this discrepancy crosses with derivative of one strict sign.
The whole segment between the parameters remains in that
interval: a differentiable function with negative derivative
there cannot reenter it upwards. Hence
\[
       |\varepsilon-\varepsilon'|\le C\left(C_1^n e^{-An}
                          +(0.51)^{n-j}\|z-z'\|\right).         \tag{R6}
\]

For the later pair remove the common initial segment and
common final segment. Their remaining length \(l\) lies between
\(2j\) and \(4j\), and the removed suffix has length below
\(j\). Let \(y,y'\) be the images of \(z,z'\) under the
respective suffix maps at their own parameters. Use (R5)
at the first parameter for \(y,y'\). Each discrepancy at
its own strength is \(O(C_1^n e^{-An})\), and changing
strength at a fixed input costs \(O(|\varepsilon-\varepsilon'|)\).
Invert the removed suffix, again charging the change of
parameter at a fixed input. Thus for a fixed \(C_2>1\)
\[
        \|z-z'\|\le C C_2^j
                       \left(C_1^n e^{-An}+|\varepsilon-\varepsilon'|\right).
                                                                  \tag{R7}
\]
Choose \(\theta<1/8\) so small that
\((0.51)^{1-\theta} C_2^\theta<1\). Combine (R6) and (R7)
and absorb the decaying coefficient. The parameter set for
a fixed four-word test has diameter at most \(C_3^n e^{-An}\),
where \(C_3\) is independent of \(A\).

There are at most \(2^{4n}\) tests. The limsup of their
witness sets has dimension at most \(4\log2/(A-\log C_3)\).
Every collapsed parameter belongs to this set for **each**
sufficiently large integer \(A\). Let \(A\to\infty\), then
exhaust the positive weak strength range by compact intervals.
This proves that (U23) holds for every ergodic input outside a
single zero-dimensional exceptional set of strengths. No
countable union over the input laws was taken.

## 5. Sparse endpoints and completion of R3

The uniform two-tail estimate (Q28) cannot hold for all pairs
here. Indeed on every critical chart the empty forecast
takes the midpoint at some \(x\), and \(V(x)=V(-x)\).
We need only the sparse-list conclusion of
[Q §§7.2, 9.3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-one-reading.md).

Work again on a compact interval of positive strengths.
Fix any sufficiently large integer \(C_*\). Among tails
eventually constant after \(C_* n\) letters and with at most
\(\theta_* n\) changes there are at most \(e^{b n}\)
possibilities for all large \(n\), with \(b\downarrow0\)
as \(\theta_*\downarrow0\). The same list bound holds
for their suffixes, enlarging the list by a polynomial if
needed. For opposite-start pairs in the list the strength
set where the first state-coordinate distance is at most
\(e^{-n/10}\) has diameter \(O(e^{-n/10})\) by (R2).
Thus the limsup exception has dimension at most \(20b\).
Taking the intersection of these exceptions for decreasing
positive sparsity thresholds gives a set of dimension zero.
Outside it, at some sufficiently small threshold and every
smaller one, all such pairs have state distance at least
\(e^{-n/10}\) eventually.

Fix a strength outside that exception and the one of §4.
For two listed tails split after \(k<c_0 n\) common symbols,
remove the common prefix. A scalar difference at most
\(e^{-n/2}\) then requires the normalized difference divided
by the new pair's state distance to be at most
\(C_\epsilon e^{-0.4n}0.49^{-k}\). The corrected coordinate
\(G_p\) has this same estimate up to constants.
On one such small-difference test the vertical state discrepancy
is at least half the state distance. Subtracting the two plane
quotients for any two histories in the event gives a difference
between the corrected scalar discrepancies of magnitude at least
\[
       c\,|\Delta b_2|\,\|V(x)-V(y)\|.
\]
Indeed after division by \(\Delta b_2\) the new functional
is \(u_2+O(\epsilon)\) in \(C^1\) on the state ball,
by the bound on \(\Delta A\) in (U13).
The two histories in the event therefore share at least
\(c_1 n\) initial signs for small \(c_0\), by (U13).
These histories already have the removed word prepended.
Decrease \(c_0\) so at least \(c_1 n/2\) signs must agree
in the free history itself. Thus the event has probability
\(O(e^{-c_2 n})\) for the stationary history and also after
any of the polynomial window costs in the marked history
limits. Choose a still smaller \(\theta_*\) so \(2b<c_2/2\).
The same union and summation as Q §7.2 proves that every
pair of close listed tails agrees for the first
\(\lfloor c_0n\rfloor\) symbols eventually. This includes
all fixed eventually constant pairs by letting \(n\) increase.
Take the countable union of parameter exceptions over \(C_*\)
and the compact strength intervals.

To record the exact dependence of the remaining steps:

* The all-input entropy identity of §4 gives the word
  penalty (Q27) by (U24), since \(3r-a^2\sigma>0\) and
  \(\sigma<r\) with fixed margins. The same inequalities
  give the single-switch gap (U25).
* In the marked scenery argument (AC18) uses only (U20),
  now proved in §2, for the opposite branch. The proof of
  (Q32) for deep simultaneous layers uses (Q30), also
  supplied by §2. Its remaining short comparisons and
  stabilization use exactly the sparse endpoint test above.
  No arbitrary prescribed pair is asserted to have distinct
  state coordinates.
* The four-point coefficient in (U17) is nonzero because
  \(s<1/4\); its calculation uses only \(a>0\) and the
  first two coordinates. This distinguishes the terminal
  charts in the proportional-scenery argument. Center
  uniqueness for a polynomially dominated random history
  follows from (U10), (U20) and the high sampled density
  exactly as in U §6. The terminal matching exclusion uses
  (U19) for the common future and Gibbs comparison, without
  any pointwise separation of opposite-sign full states.

The ladder selection, two-grid tests and posterior-pair
argument of U §6 thus give (U9) in the specified range.
The exact inverse follows by sending the requested fraction
to zero. This proves R3, with the discretized sumset theorem
in January as an input. The exceptional set is a set of
**strengths** for the fixed Jacobi data \(s,a\).
The theorem does not require a random initial chart.

In particular the three-state family, on this complement,
has critical recovery and Hankel rank exactly three. The
independence of \(1,f,e_2\) on the three-point space and
the two nonzero links give both the Gram lower bound and
the three-state upper bound as in U §7. Thus a rank-four
sector is unnecessary for the recovery phenomenon. The
rank-three example also separates a pointwise state-injectivity
hypothesis from the statistical conclusion: at every one
of these parameters some two distinct histories have the
same full predictive state.

## 6. Three states can reproduce the two leading sphere invariants

The rank-three collision in §1 precludes the lower bound (X12)
at all pairs. In a **typical radial germ** the missing estimate
has a polynomial-loss substitute. In particular the moving
maximum signature (U31) is attainable already with three
hidden states. In ordinary bi-Lipschitz observation coordinates
two states cannot produce that signature.

For any angle pair \(p,q\), put \(\delta(p,q)=\|Z_p-Z_q\|\)
as in U. The quotients on the full state plane give
\[
  |T_p(x)-T_p(y)|+|T_q(x)-T_q(y)|
         \ \ge\ c_\epsilon\delta(p,q)\,\|V(x)-V(y)\| .           \tag{R8}
\]
Indeed in the corrected coordinate use \(G_p\) together with
\((G_q-G_p)/(b_q-b_p)_2\). These jointly differ from the
two identity coordinates by \(O(\epsilon)\) in derivative norm,
as in §3. Also \(\delta(p,q)\asymp|(b_q-b_p)_2|\) by (U13).
The fractional and affine normalizations are uniformly
bi-Lipschitz at fixed strength.

For any prefix \(w\), the least singular value of the
projective secant from its two terminal inputs is at least
\(c C(w)\). In fact the exact secant is the derivative at
one terminal point times the vector difference and a scalar
bounded above and below, by subtracting the two projective
fractions. The derivative has norm \(O(A(w))\) by (U14)
and determinant comparable to \(A(w)C(w)\) by §3.
Thus for a split after \(w\) the right side of (R8) is at least
\[
          c_\epsilon\delta(p,q) C(w)
                      \|V(\sigma^{|w|}x)-V(\sigma^{|w|}y)\|.
\]
For the actual sign sample the last factor has a polynomial
lower bound simultaneously against **all** opposite first
digits at every suffix. Indeed at depth
\(\lceil0.6\log_2(1/u)\rceil\) the strip proof of (R3),
omitting the final second-input probability, gives
\[
 \Pr_\nu\left\{\inf_{z:\ z_0\ne x_0}\|V(x)-V(z)\|\le u\right\}
                              \le C_\epsilon u^{1/4}.
\]
Use stationarity, summation at \(u=(1+n)^{-8}\) and positivity
of the infimum almost surely also at the finitely many early
times. Hence (X12)'s lower bound holds for every sampled
first input against arbitrary other inputs, with extra factor
\(c(x)(1+|w|)^{-8}\) for almost every \(x\). The upper
comparison in (X12) is unchanged as it uses only (U15)
and the fractional postcomposition. For a fixed finite tuple
of distinct charts the simpler upper bound by
\(C_\epsilon(|\Delta_p|+C(w))\) also follows from (U14).

**Radial consequence.** For any fixed tuple containing at
least two distinct charts, any sufficiently small positive
critical strength, and its ordinary joint law \(\mu\),
the logarithm of the radius-\(e^{-l}\) mass at the sampled
reading \(Y(x)\) satisfies almost surely at integer \(l\),
\[
 l+\log\mu(B(Y(x),e^{-l}))=
         \max_{\tau_C(l)\le i\le\tau_W(l)} R_i
                               +O_x(\log(2+l)).                 \tag{R9}
\]
Here the two stopping depths use the transverse scale \(C(w)\)
and primary scalar width \(W_w(p)\), at threshold \(e^{-l}\).
Indeed every point of the ball shares the transverse prefix
up to \(O_x(\log(2+l))\) earlier steps by the preceding bound;
only depths \(O(l)\) need testing. Conversely, sharing a
prefix a fixed number of steps past the transverse crossing
and falling in the primary scalar ball of radius \(c e^{-l}\)
suffices. For both inclusions apply the supplied-prefix estimate
from (U10) simultaneously for all depths \(O(l)\), enlarging
the logarithmic error so that the exceptions are summable.
A primary ball is bounded between a containing-point cell
in a finer mesh and a few adjacent cells in a comparable
mesh. The neighboring mass ratio with the prefix retained has
the same exponential tail by counting, also simultaneously
in the prefix lengths. The lower and upper stopping depths
are separated by order \(l\) almost surely, and changing
the endpoints of the maximum by \(O_x(\log(2+l))\) steps
costs that order by bounded increments. This proves (R9).

Consequently the log-radius empirical profile and the full
leading moving-maximum law in
[the radial germ calculation (X26)](crossover.md) follow with
\(\theta=\chi/\chi_2\), \(c=v/\sqrt\chi\). Indeed the clock
replacement and Brownian exit embedding there apply to the
centered bounded Hölder sums by (U11)–(U12). The extra
logarithmic error in (R9) vanishes at their scale. No generic
exceptional strength has been discarded for this assertion.
For the strengths where R3 applies, the shifted prefix
decoding theorem (X14)–(X15) also applies. Its only use of
the lower comparison in (X12) is to force agreement through
a strictly smaller linear prefix. The logarithmic loss above
is absorbed by that strict margin, uniformly over the list
of charts because the loss depends on the first input only.

### Matching an arbitrary fixed dimension

Take \(a^2=1/2\) and a specified round dimension \(d\).
At zero strength set \(s_0=2^{-2(d+1)/d}<1/4\), which lies
strictly in the permitted open range. Along the three-state
equality family with \(e=\epsilon^2\), the map
\((e,s)\mapsto(c,\theta)\) has invertible derivative at
\((0,s_0)\). Its first row is
\((\sqrt{V_0/\log2},0)\) by (R1) and the second diagonal
entry is \(\log2/(s_0(\log s_0)^2)>0\), since
\(\chi_2=-\log s+O(e)\). Exactly as in U §8, choose the
analytic extension of \(v\) from \(e>0\).
The targets of the spherical height family at that \(d\)
tend to the same point. Therefore every sufficiently weak
positive target on that critical branch has **exactly**
the same two invariants as a genuine three-state filter.
This applies also to any one fixed allowed third-harmonic
perturbation, using its analytic equality branch. The filters
then share the leading one- and two-chart Brownian radial
signatures, not the underlying word table.

The matching parameters lie on an analytic curve
\(s=s_0+O(e)\): the derivative of \(e\) with respect to
the sphere's squared strength at zero is strictly positive.
Sections 1–5 work on this curve as well. The constants
and cones use strict margins at \(s_0\), and (R1)–(R2)
have the same differentiated leading term by analyticity.
Thus the single- and joint-chart decoding conclusions agree
outside a zero-dimensional set of target strengths too,
using that the correspondence is locally bi-Lipschitz on
compact positive subintervals.

**Sharpness of three for the radial signature.** For a
two-state hidden law any finite list of ordinary forecasts
after prescribed finite continuations is a Lipschitz image of
an interval when the likelihoods are strictly positive.
Indeed they are ratios of linear forms of the current probability
vector on a segment, with each denominator bounded away from
zero. The support after a bi-Lipschitz change has covering
number \(O(r^{-1})\) at radius \(r\). The same obstruction
holds for any law on a set with this covering bound: the
probability of a sampled radius-\(e^{-l}\) mass below
\(e^{-l-\eta\sqrt l}\) is at most \(C e^{-\eta\sqrt l}\)
by covering at half that radius and summing the masses of
the covering sets containing such a point. This is summable
for integer \(l\). Interpolation by monotonicity gives
\[
     \liminf_{l\to\infty}
     \frac{l+\log\mu(B(Y,e^{-l}))}{\sqrt l}\ge0
                                   \quad\text{almost surely}.
\]
But the calibrated two-chart signature in (U31) has strictly
positive mass on the negative half-line since \(c,\theta>0\).
Thus within ordinary bi-Lipschitz coordinates the minimum
number of hidden states reproducing these leading scalar-pair
statistics is **three**, for every fixed sphere dimension,
including four. This lower bound concerns finite lists of
the stated readings and ordinary metric calibration. It makes
no claim for arbitrary nonlinear powers of a metric or for
a complete identification of the source. Indeed the sphere
table has infinite Hankel rank and the three-state table
has no nonconstant connected smooth heat realization, by
the polynomial argument of U §7.

## 7. A wider odd perturbation theorem

Use any fixed round sphere and the real zonal basis of U §7.
Let \(f=e_1+\gamma e_3+\eta g\), where \(g\) is any real
bounded odd function of the height, orthogonal to \(e_1,e_3\)
and \(\|g\|_\infty\le1\). No bandwidth or smoothness is assumed
for this part. Let \(e=\epsilon^2\), use the critical heat
branch and set
\[
      s_0=2^{-2(d+1)/d},\qquad
              c_*=\frac{a_2 a_3 s_0}{1-s_0}.
\]
There are positive dimension-dependent constants
\(\epsilon_0,\gamma_0,c,K\) such that the arcsine and logarithmic
conclusions (U9)–(U10) hold for the actual row and every prescribed
chart whenever \(0<\epsilon<\epsilon_0,\ |\gamma|\le\gamma_0\)
and either
\[
 \begin{array}{lll}
   \text{(i)} & e+|\eta|\le c|\gamma|,\\
   \text{(ii)}& \eta=0,\qquad |\gamma+c_*e|\ge K e^2 .
 \end{array}                                                     \tag{R10}
\]
The fixed distinct-chart comparisons of U §9.6 also apply.
In particular the excluded region for the pure two-mode sensor
can be narrowed to a strip of width \(O(\epsilon^4)\) around
a specified negative quadratic coefficient. No failure of
recovery in that strip is asserted.

### Corrections and checks for the original perturbation

The switched first coordinate requires retaining the **whole**
normalizer in the odd-coordinate elimination. Write \(t=\lambda_3\),
\(r=\lambda_1\), \(s=\lambda_2\), and let \(u_+\) be the
constant-plus state. With \(f_j=\langle f,e_j\rangle\), set
\[
       b=\epsilon\sum_{j\ge1}\sqrt{\lambda_j} f_j u_{+,j}.
\]
The switched state at \(+-^\infty\) has odd coordinate
\((1-2\lambda_j+b)u_{+,j}/(1-b)\). At \(\eta=0\) one has
\[
      b=e\left(\frac r{1-r}+
                    \gamma^2\frac t{1-t}\right)+O_d(e^2),
   \qquad
      1-2r+b=e\gamma^2\frac t{1-t}+O_d(e^2).                   \tag{R11}
\]
Thus the switched difference in coordinate one is
\(O_d(\epsilon^3\gamma^2+\epsilon^5)\) and generally has
a nonzero cubic term for fixed \(\gamma\ne0\). The needed
coarse estimate in U §9.3 is \(O(\epsilon^3)\); it survives.
The version for (i) has the additional term
\(O_d(\epsilon^3\eta^2)\). Indeed the order-two contribution
of the extra odd modes is the sum of squares
\(\eta^2\sum_{j\ge5}\lambda_j|\langle g,e_j\rangle|^2/(1-\lambda_j)\),
times \(e\). The critical expansion for \(r=1/2+e/2+O(e^2)\)
has the same leading term because the \(01\) coupling is
unchanged and all lagged second-order terms have zero fair mean.

There is a further detail at a short actual row. In U §9.4
the preliminary cone entry \(y\le C\epsilon x\) controls all
complementary discrepancies but by itself does not give
the \(O((|\gamma|+\epsilon^2)x)\) even-complementary bound
when \(|\gamma|\ll\epsilon\). After the initial entry extend
the common word by a further \(O_d(1+\log(1/\epsilon))\)
digits. At this point each plane was already within
\(O(\epsilon^3)\) of its reference. The same-parity off-diagonal
derivative entries are therefore \(O_d(\epsilon^2)\) and
the opposite-parity entries \(O_d(\epsilon)\), exactly as
in §9.2; the small shift in the base does not change these
orders. The odd discrepancy normalized by \(x\) is \(O_d(\epsilon)\).
The normalized even-complementary error \(u\) then satisfies
\(u_{\rm new}\le0.6u+C_d\epsilon^2\), since the zero-strength
relative contraction is at most \(0.52\). Thus
\(u=O_d(\epsilon^2)\) after the additional digits.
The leading secant retains a fixed positive factor per step.
This restores the stronger parity bound needed for the full
short-row argument.

### Infinite odd tails

The operator norm of multiplication by the change to \(e_1\)
is \(O_d(|\gamma|+|\eta|)\) and parity still interchanges
exactly. The initial wedge changes by \(e_0\) wedged with
\(\sum_{j\ge3}\sqrt{\lambda_j/r}\,f_j e_j\), of that same norm.
All three normalized projective recursions are analytic in the
strength with uniform contraction; the arguments use bounded
operators, not a finite number of transverse coordinates.
The actual-to-reference decay is \(C_d(|\gamma|+|\eta|)b_0^n\)
for any fixed \(b_0\) between the limiting plane ratio and
\(1/2\), after weakening the window. The child widths and
probabilities have the same small perturbations as required in
the crude word estimate: the first-order extra state in odd
degrees has norm \(O_d(\epsilon(|\gamma|+|\eta|))\), paired
in the actual row with coefficients \(O_d(|\gamma|+|\eta|)\).
The reference first-coordinate leading term remains the
ordinary dyadic one.

The \(02\) coefficient at first order still uses
\((a_2+\gamma a_3)\sqrt{\sigma}\), since
\(e_1 e_2=a_2 e_1+a_3 e_3\). The even-complementary plane
and line estimates in U §9.2–§9.3 hold with \(|\gamma|\)
replaced by \(|\gamma|+|\eta|\); the proof is the same
two-block derivative recursion, whose new forcing has this
operator-norm bound. More explicitly the odd state above
degree three has norm \(O_d(\epsilon|\eta|+\epsilon^3)\),
and the other even-sum plane coordinates have norm
\(O_d(\epsilon(|\gamma|+|\eta|)+\epsilon^3)\).
For the derivative test (F9) the new transverse inner products
alter its normalized leading expression by
\(O_d((|\gamma|+|\eta|)^2+\epsilon^2)\), by the same
parity split. The cross-ratio test (U17) has a relative
\(O_d(|\gamma|+|\eta|+\epsilon^2)\) error. Both strict
lower margins persist. The \(03,02\) forcing coefficient
in the normalized secant recurrence is
\(i\epsilon\sqrt{\zeta}(a_3+O_d(|\gamma|+|\eta|))\)
up to \(O_d(\epsilon^2)\); here
\(\zeta=\lambda_3/\lambda_2<1/2\) with a fixed margin.
Consequently \(|\Delta b_3|\ge c_d\epsilon|\Delta b_2|\)
on the long paired secants used in (U16).

For a near contact in (U16), comparison with the switched
endpoints gives a total horizontal inward displacement
\(O_d(\epsilon^3)\). The derivative cone used here has even
slope \(O_d(\epsilon)\) and higher odd slope
\(O_d(|\gamma|+|\eta|+\epsilon^2)\), since only the opposite
parity block is forced at first order. Thus in the input
difference \(H\) the second and other even coordinates have
norm \(O_d(\epsilon^4)\), and
\[
 H_3=2\epsilon\gamma(1-2t)\sqrt t/(1-t)+O_d(\epsilon^3),
     \qquad \|H_{\rm odd,\ge5}\|=O_d(\epsilon|\eta|+\epsilon^3).
\]
Each corrected endpoint-near reading is \(O_d(\epsilon^3)\).
The term \(\Delta b_3 H_3\) has absolute value at least
\(c_d\epsilon^2|\gamma\Delta b_2|\) under (i). Other numerator
terms cost at most
\(C_d(\epsilon^4+\epsilon^2|\eta|)|\Delta b_2|\).
For the denominator discrepancy use the small corrected
reading times \(O_d(\epsilon|\Delta b_2|)\); the variation
of the reciprocal denominator between the two inputs costs
\(O_d(\epsilon^2)\) times a numerator discrepancy
\(O_d(\epsilon^2|\Delta b_2|)\). Hence the lower angular test
holds with a strict margin by decreasing \(c\) in (i).
These estimates do not sum individual errors over the high
modes: the transverse blocks use the Hilbert norm and the
operator bound on the perturbation.

All remaining transfers in U §§4–6 use precisely these tests,
the same widths and the likelihood identity. In particular
the normalized plane correction on actual finite rows is
handled using the near-one interval exponent \(\alpha\)
with \(2b_0^\alpha<1\), and the strengthened short-row
cone entry above. In the endpoint penalty the higher-order
error after subtraction at the constant history, compared
with the height-only lag terms, has Hölder norm
\(O_d((|\gamma|+|\eta|+\epsilon^2)\epsilon^2)\)
by analytic dependence of the uniformly contracting
operators. For an invariant law its integrated size costs
that factor times the switch frequency by summing the
geometric variations to the first switch. The same
comparison costs the factor times the number of switches
on a finite changing path. Therefore the two strict action
bounds and the landmark recognition survive. This proves
(i), including the fixed-pair argument with the finite
row enlargement in U §9.6.

### Crossing the quadratic scale

For (ii) it remains to consider \(|\gamma|\le C_0\epsilon^2\)
with fixed large \(C_0\), since larger values are covered by (i).
All reference projections in (U29) are now of tridiagonal
orders through the first three coordinates; in particular
\(\|u_{\rm odd,\ge5}\|=O_d(\epsilon^5)\).
To verify the latter, the linear term from the constant
vanishes in those modes for all \(\gamma\), the cubic
coefficient vanishes there at \(\gamma=0\) by the Jacobi
bandwidth and changes by \(O_d(\gamma)\), and the remainder
is bounded uniformly by analyticity and parity.
The even components have norm \(O_d(\epsilon^2)\).
At the constant plus state its third component has expansion
\[
   u_{+,3}=\frac{\epsilon\sqrt t}{1-t}
                     (\gamma+c_*\epsilon^2)+O_d(\epsilon^5).
\]
Indeed the direct first-order forcing is the measured third
coefficient, while the cubic term at \(\gamma=0\) is
\(a_3\sqrt{st}Y/(1-t)\) with \(Y=a_2\sqrt{s_0}/(1-s_0)\)
at the limiting heat step. Moving \(r\) by \(O(e)\) changes
the cubic term only at fifth order.

By (R11) and parity the switched horizontal difference is
\(O_d(\epsilon^5)\). Its third component is \(O_d(\epsilon^3)\),
weighted in the corrected numerator by \(O_d(\epsilon^2)\);
the high odd components are \(O_d(\epsilon^5)\).
Thus a near contact as in (U16) now forces inward horizontal
displacement \(O_d(\epsilon^5)\), and
\[
 H_1=O_d(\epsilon^5),\quad
 \|H_{\rm even}\|=O_d(\epsilon^6),\quad
 H_3=\frac{2\epsilon(1-2t)\sqrt t}{1-t}
                  (\gamma+c_*\epsilon^2)+O_d(\epsilon^5),
 \quad \|H_{\rm odd,\ge5}\|=O_d(\epsilon^5).
\]
In subtracting the corrected quotients the other numerator
terms cost \(O_d(\epsilon^6|\Delta b_2|)\) by (U30).
For the denominator the bound improves as well. One has
\(\Delta A_{\rm even}=O_d(\epsilon|\Delta b_2|)\)
and \(\Delta A_{\rm odd}=O_d(\epsilon^2|\Delta b_2|)\)
on coordinates above one. Hence
\(|\langle\Delta A,u\rangle|\le C_d\epsilon^3|\Delta b_2|\)
on the two inputs. Multiplication by the individual
\(O_d(\epsilon^3)\) readings costs the required sixth order.
The change of the fixed reciprocal denominator across the
inputs is \(O_d(\epsilon^5)\) or smaller by the previous
display and \(\|A\|=O_d(\epsilon^2)\), multiplying a numerator
discrepancy of order \(O_d(\epsilon^2|\Delta b_2|)\).
The recovered lower term is therefore at least
\[
       c_d \epsilon^2|\gamma+c_*e|\,|\Delta b_2|
                -C_d\epsilon^6|\Delta b_2| .
\]
Taking \(K\) large in (R10) proves the angular margin and
completes (ii). Its deterioration with the fixed strength
changes the onset of the estimates, not the strict powers
chosen before the weak window.

## 8. The same germ invariants with finite or infinite mixed-clock dimension

For every fixed \(d\), including \(d=4\), there are two strictly
increasing analytic sensors on the same round height interval,
on their respective weak positive critical branches, with all
of the following properties.

* Their one- and two-chart leading radial laws agree exactly,
  including both \(c=v/\sqrt\chi\) and
  \(\theta=\chi/\chi_2\), and so do their single- and
  shifted two-reading arcsine laws at the ordinary clock.
* Both have least smooth ordinary heat dimension \(d\).
* At mixed positive heat gaps, one has minimum directed
  dimension one and minimum reversible dimension two under
  the placement conventions of U and the earlier construction.
  The other has **no finite directed placement dimension**
  under stationary concentration, and hence no such reversible
  placement either.

The distinction in the last statement uses mixed gaps with
a positive accumulation point and a common finite jump cap.
No claim about an infinite minimum at a single clock for the
second sensor is made here.

Choose a nonzero real analytic odd tail
\(g=\mathrm{const}\sum_{j\ge5,\ j\ {\rm odd}} e^{-j^2}e_j\)
with norm at most one on the interval. This series extends
to every compact complex disk: the Jacobi recurrence and
positive infimum of the links give at most exponential growth
of the polynomials on each fixed disk. In the family (R10)
use a small fixed nonzero \(\gamma\) and take first \(\eta=0\),
\(e>0\) sufficiently small with strict margin in (i).
The quantities \(r,c,\theta\) on the equality branch depend
analytically on \(e,\gamma,\eta\) near this choice. Indeed the
heat diagonal is analytic in \(r\) in operator norm, the
columns are obtained by common analytic contractions, and
the positive leading coefficient in \(v^2/e^2\) permits the
square root. Orthogonality of the tail leaves the \(01\)
entry one. The equality derivative in \(r\) is nonzero near
the limiting step.

At \(\eta=0\), the Jacobian of
\[
      (e,\gamma)\longmapsto
               \left(c,\frac{\theta-\kappa_d^{-1}}{c}\right),
        \qquad \kappa_d=2(d+1)/d,
\]
is invertible throughout a small neighborhood of \((0,0)\),
including our fixed positive choice. For completeness, in the
third minor the leading determinant is
\(rs(1-(1+Y)e)\) with \(Y=(a_2+\gamma a_3)^2\);
the other second-order lag terms have zero fair mean.
Thus \(\partial_e\theta|_{e=0}=(\kappa_d-Y)/
(\kappa_d^2\log2)\). Write \(r_0=1/2,\ \sigma_0=2s_0\)
and \(P_j=3r_0^j-a_2^2\sigma_0^j\).
In the leading variance coefficient the new lag terms
outside the \(02\) component are quadratic in \(\gamma\),
since each new matrix element is paired with its transpose.
Hence the log derivative in \(\gamma\) of the second coordinate
at the origin is
\[
     2a_2a_3\left[-\frac1{\kappa_d-a_2^2}
             +\frac{\sum_j P_j\sigma_0^j}{\sum_jP_j^2}\right]<0 .
\]
The ratio is at most \(1/(3r_0/\sigma_0-a_2^2)\), and
\(3r_0/\sigma_0=3\cdot2^{2/d}>2+2/d\).
The other coordinate has strictly positive \(e\)-derivative
and zero \(\gamma\)-derivative there. This verifies the
local inverse used in U §10.

Now fix the two output invariants. The implicit function theorem
provides \(e(\eta),\gamma(\eta)\) preserving both of them
exactly for small \(\eta\), with \(r(\eta)\) given by equality.
Take a nonzero \(\eta\) small enough to retain the weak margins,
positive emission probabilities and a strictly positive
derivative of the sensor with respect to height on the full
interval. The latter holds because the first mode has constant
positive derivative and both perturbations are small in \(C^1\).
By (R10) both satisfy the same critical theorems. The
fixed-pair comparisons give the same two-chart
moving maximum, from which the germ signatures in the first
assertion follow. There is no assertion that all their
realized radial mass functions coincide.

In both cases the reached subspace is the entire radial
\(L^2\). It reduces the heat step and the mark multiplication
by the same positive-step cancellation as in U §7, and contains
polynomials in an injective continuous mark. The smooth inverse
of that mark gives normalized height by functional calculus
on any smooth competitor, when the competing mark is smooth.
For a merely continuous competing mark use the transferred
two-time and higher integer powers of the heat step: on the
cyclic space the inverse-height member has a single positive
heat eigenvalue. It is therefore a smooth eigenfunction by
heat smoothing even in this case. Its square is a combination
of constants and a degree-two heat eigenfunction, so the
height-gradient identity and rank-\(d\) pole test in U §7
and §10 again force dimension at least \(d\). The spheres
attain it.

For the cubic mark the bounded radial shifts give the directed
construction at dimension one and the reversible construction
at two for mixed gaps by the constructions cited in U §10.
The one-step selector there supplies the reversible lower
bound. For the nonpolynomial mark let \(P_j\) now denote projection
onto radial degree \(j\). Already
\(P_j M_f P_0\ne0\) at every odd \(j\ge5\), by the explicitly
chosen nonzero coefficients. The one-step-from-the-constant
bound (RZ3) of
[the mixed-gap realization theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md)
gives a contradiction: arbitrarily many orthogonal terminal
energies at length one would have to fit in a fixed finite
jump ball since \(\operatorname{rank}P_0=1\). This uses the
condition \(\log N_\pi(e^{-u})=o(u)\) on the stationary
site law. No spectral cutoff of the nonpolynomial mark is
assumed. In particular any prescribed positive lower spacing
and finite jump bound lead to the same obstruction.
