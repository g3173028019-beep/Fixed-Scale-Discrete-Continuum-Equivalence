# Recovering the process from a single unlabelled metric fiber

**No probability measure is needed in §§5 and 7.** An unlabelled
metric fiber determines the whole stationary cosine process if two
incommensurate lengths govern successive signs or successive
agreements and changes. The lengths, the convention, and the
calibration errors of (V13) may all be unknown. The proof recovers
an entropy function by counting branch points, then uses its two
boundary singularities to recover the hidden count axes. It applies
throughout the positive-pressure window at a typical reading in length.

**With a posterior measure** the metric hypotheses can instead be
weakened in other directions. Sections 1–4 use an unknown combination
of four geometric costs. Section 6 permits any strictly positive
Hölder cost with only its stationary mean supplied, and identifies
the projected integrability endpoint even without that mean.

## The mixed-cost inverse

A single typical forecast fiber, supplied as a metric probability
space, identifies the stationary cosine sign process even if its
metric mixes symbolic depth, information, first width and second
width in unknown proportions and unknown units. Only six scalar
coefficients of an intrinsic ball-moment function are needed.
This extends the single-clock inverses in [review-fiber](review-fiber.md).
No binary addresses, digit labels, angular coordinate, initial chart
or forecast level are needed. The posterior probability does matter
in this first observation model.

## 1. Statement and intrinsic data

Fix a sufficiently weak positive cosine strength \(\epsilon\) and
heat multiplier \(r\) in the transition window
\[
             e=\epsilon^2,\qquad
             |r-1/2-e/2|\le e^2,\qquad h_\nu>\chi_\nu.
\]
Use the actual stationary sign law \(\nu\), its log probability
potential \(\psi\), and the geometric log widths \(\phi,\xi\).
Put \(U=\psi-\phi\). The hidden cost is
\[
           \Lambda=a_0+a_1(-\psi)+a_2(-\phi)+a_3(-\xi),
           \qquad a_i\ge0,\quad \sum a_i>0.                    \tag{V1}
\]
For a common prefix \(w\) of length \(n\) use cost distance
\(d_\Lambda=\exp(-\inf_{[w]}S_n\Lambda)\). The supplied metric \(d\)
may be any metric on the fiber comparable to this one, with unknown
constants. More generally allow
\[
        \log d(x,x')=\log d_\Lambda(x,x')+o(n)
                             \quad(n=|x\wedge x'|\to\infty)      \tag{V2}
\]
uniformly, assuming the supplied metric induces the topology of the
fiber. This allows subexponential changes of resolution, as well as
unknown power changes through the overall scale in (V1).

**Theorem.** For each finite or infinite initial chart, at almost
every forecast value in length, equivalently for almost every sampled
forecast, the isometry class with its exact posterior determines
\(e,r\) and all four weights. It therefore determines the entire
stationary law and its scalar forecast dynamics in the given family.

Let \(\pi\) be the supplied probability. Observe
\[
 L(t)=\lim_{\rho\downarrow0}
    \frac{\log\int \pi(B_d(x,\rho))^t\,d\pi(x)}{\log(1/\rho)},
         \qquad Q_j=[t^j]L(t),\quad 1\le j\le6 .                 \tag{V3}
\]
Only the right germ at \(t=0\) is necessary. Unknown sign names
are immaterial by reflection symmetry. The theorem does not claim
to identify the individual chart or reading from their unlabelled
metric presentation.

Indeed, for \(d_\Lambda\) these are the posterior sums of order
\(1+t\) in [the constrained formula (F12)](review-multifractal.md).
The constraint is inactive near 1. Therefore \(L\) is analytic
there and
\[
                  P(\psi+t U-L(t)\Lambda)=0.                   \tag{V4}
\]
Since \(d_\Lambda\) decays exponentially in \(n\) above and below,
(V2) permits comparison of radii with \(\rho^{1\pm\eta}\), for
each fixed \(\eta>0\), at all sufficiently small radii. Pairs with
bounded prefix length have a positive minimum \(d\)-distance by
compactness and compatibility. Taking \(\eta\downarrow0\) gives
the same \(L\). Thus the calculation uses just the given balls.
All arguments below concern identifiability from exact asymptotic
data, without a claim of well-conditioned finite sampling.

## 2. Three independent perturbations of distance

Let \(\mathbb E_0\) denote expectation for fair independent signs.
For \(j=1,2,3\) write
\[
  J_j(r,z)=\sum_{k\ge1} r^{(2j-1)k} z_0 z_k,\qquad
  \varphi_j(z)=\log\langle E_j,(\wedge^j M_{z_0})V_j(\sigma z)\rangle
\]
in the symmetric minor notation of [bridges](bridges.md).
The representatives
\[
 \psi=\varphi_1-\log2,\quad
 \phi=\varphi_2-2\varphi_1,\quad
 \xi=\varphi_3-\varphi_2-\varphi_1
\]

affect the original Birkhoff sums only by bounded errors. The
following functions extend analytically in \(r,e\) in a fixed
Hölder norm near \(1/2,0\):
\[
 H_j=\frac{\varphi_j-\mathbb E_0\varphi_j}{e c_j},\qquad
       c_1=1,\quad c_2=c_3=1/2,\qquad H_j(r,0)=J_j(r).
                                                               \tag{V5}
\]
To see this, use the normalized exterior powers at the leading
\(j\)-plane. At zero strength a first-order transition out of that
plane can only replace the last occupied mode \(j-1\) by \(j\).
Their relative eigenvalue is \(r^{2j-1}\), and in the symmetric
letters the leading-normalized off-diagonal entry is
\(s\epsilon\, r^{(2j-1)/2}\sqrt{c_j}\) to first order, by the
cosine multiplication rule. Pulling the previous transition
through \(k-1\) diagonal steps and returning in the current
letter contributes \(e c_j r^{(2j-1)k} z_0 z_k\) to the log
normalizer. The one-letter second-order diagonal term is constant.
No products of first-order log terms occur since those terms vanish.
Uniform analytic contractions of the three normalized exterior
actions give analytic Hölder remainders. Conjugating by the diagonal
sign \((-1)^i\) on mode \(i\) changes the sign of \(\epsilon\)
and leaves the scalar minors unchanged, proving analyticity in
\(e\).

Consequently
\[
 \begin{split}
 U&=\mathbb E_0U+e C,\qquad C=3H_1-H_2/2,\\
 \mathbb E_0 U&=-\log(2r)+e+O(e^2),\\
 \ell&=\mathbb E_0\Lambda,\qquad
 \frac{\Lambda}{\ell}=1+\sum_{i=1}^3 b_i H_i,\\
 (b_1,b_2,b_3)&=\frac e\ell
   \left(-a_1+2a_2+a_3,\ \frac{-a_2+a_3}{2},\ -\frac{a_3}{2}\right).
 \end{split}                                                   \tag{V6}
\]

The constant in \(U\) uses the determinant \(1-e\) in the
two leading modes. Since the four cost means tend respectively
to \(1,\log2,\log2,4\log2\), we have \(b_i=O(e)\) uniformly in
the nonnegative weights. Introduce \(g=(\mathbb E_0U)/e\).
In the transition window \(g=O(e)\), and the implicit equation
\(\mathbb E_0 U(r,e)=eg\) determines a unique analytic function
\(r=r(e,g)\) near \(1/2\), since the derivative in \(r\) at zero
strength is \(-2\).

## 3. Normalizing the unknown horizontal and vertical scales

Define \(\mathcal F(x)=\sum_{j\ge1}F_j x^j\) by
\[
   P\left(\psi+x(g+C)
      -\mathcal F(x)\left(1+\sum_{i=1}^3 b_i H_i\right)\right)=0
                                                               \tag{V7}
\]
with the preceding substitution for \(r\). It is analytic near
\(x=e=g=b_i=0\) by the transfer gap and implicit differentiation.
At actual parameters,
\[
              Q_j=e^j F_j/\ell.
\]
At \(e=g=b=0\) put
\[
 f(x)=P(x C_0)-\log2,\quad C_0=3J_1-J_2/2,\quad
 M_i(x)=\int J_i\,d\mu_{x C_0},\qquad J_i=J_i(1/2,\cdot).
\]
The derivatives at this base of the analytic function in (V7)
are
\[
   \mathcal F=f,\qquad \partial_g\mathcal F=x,\qquad
                      \partial_{b_i}\mathcal F=-f M_i .
\]
Here \(r(0,g)=1/2\) for every small \(g\), and \(\mu_{xC_0}\)
denotes the equilibrium state. The relevant nonvanishing determinant
is
\[
  \Delta=\det\big([x^j](f,\ x f',\ fM_1,\ fM_2,\ fM_3)\big)_{j=2}^6
                           \ne0 .                               \tag{V8}
\]

Section 4 gives a finite rational verification, including
\(f_2=3533/2520,\ f_3=442129/158760\), both strictly positive.

From (V3) compute
\[
    R=Q_3/Q_2,\qquad I_j=Q_j Q_2^{j-3}/Q_3^{j-2},
                                      \quad j=1,4,5,6 .
\]
The ratios extend analytically in the unknown normalized parameters
by \(R=e F_3/F_2,\ I_j=F_j F_2^{j-3}/F_3^{j-2}\).
They define a nonsingular map at the origin in the five coordinates
\(e,g,b_1,b_2,b_3\). Indeed \(R\) first isolates \(e\) since
\(f_3/f_2>0\). At fixed \(e=0\), \(I_1\) has nonzero \(g\)-derivative
and zero \(b\)-derivatives, using \(f_1=0\) and \(M_i(0)=0\).
On coefficients \(2,\ldots,6\) the differential of
\((I_4,I_5,I_6)\) has rank three because its last three columns
are nonzero diagonal. Its kernel is precisely the two infinitesimal
rescalings \(f,x f'\), which are independent on coefficients two
and three. Thus (V8) gives rank three in \(b\), as required.

The inverse function theorem applies on one neighborhood of the
origin. Every sufficiently weak admissible parameter and every
mixture lies in it by the uniform \(O(e)\) bounds, irrespective of
the overall distance power. Recover \(r\) from \(e,g\), and then
\(\ell=e^2 F_2/Q_2\). The triangular system (V6) recovers
\(a_3,a_2,a_1\) successively; \(a_0\) follows from \(\ell\).
The original stationary probability of every sign word \(w\) is
then \(2^{-|w|}N_1(w)\) by (B1). This proves the theorem. The same
argument permits real signed combinations with strictly positive
cost if \(\sum|a_i|/\ell\) has a prescribed uniform bound.


## 4. A finite certificate for the six coefficients

Use \(\lambda_i=2^{-(2i-1)}\) for \(i=1,2,3\). The variable
\(X_i=\sum_{k\ge1}\lambda_i^k z_k\) when prefixing sign \(s\)
changes to \(\lambda_i(s+X_i)\). The normalized transfer operator
for \(x\sum c_i J_i\) on functions of this memory vector is
\[
       {\cal L}_x h(X)
           =\tfrac12\sum_{s=\pm1}
               e^{xs c\cdot X}h\big((\lambda_i(s+X_i))_i\big).
\]
Expand its leading eigenvalue as \(\rho(x)\) and eigenfunction
as \(h(x,X)\), with \(h_0=1\) and the constant term of each
\(h_n(X)\), \(n\ge1\), set to zero. To order six the \(h_n\)
are polynomials of degree at most \(n\). Write \({\cal L}_x=\sum_j
x^j T_j\). The recursion is
\[
  (I-T_0)h_n+\rho_n
       =\sum_{j=1}^n T_j h_{n-j}
                       -\sum_{j=1}^{n-1}\rho_j h_{n-j}.
\]
On a monomial \(X^m\), \(T_0\) is triangular by degree with
diagonal \(\prod\lambda_i^{m_i}<1\) at positive degree. Solve
downward, using the final constant equation for \(\rho_n\).
Restricting the polynomial identities to the actual memory set
gives the required transfer eigenvalue series by simplicity at
zero, without needing any interior of the memory set.
Now \(\log\rho=P(x\sum c_iJ_i)-\log2\), and differentiation in
\(c_i\) gives \(x M_i(x)\) at \(c=(3,-1/2,0)\). The coefficient
at order \(n\) is a polynomial in \(c_i\) of degree at most \(n\),
so centered seven-point differentiation with unit step is exact.

The following standalone Python calculation uses exact fractions.
It gives the determinant in (V8) congruent to 588 modulo 1009,
5547 modulo 10007, and 60071 modulo 65537. Its approximate value
is \(-0.0366841250349\).

```python
from fractions import Fraction as Q
from itertools import product
from math import comb
N=6
ns=3
zero=(0,)*ns
def inc(a,k,v):
    if v: a[k]=a.get(k,0)+v
def push(m,j): # T acting on x^m times sign^j
    factor=Q(1,2**sum((2*i+1)*v for i,v in enumerate(m)))
    for k in product(*(range(t+1) for t in m)):
        if (sum(m)-sum(k)+j)%2: continue
        b=factor
        for r,s in zip(m,k): b*=comb(r,s)
        yield k,b
def press(c):
    # Ruelle series exp(s z c . x) averaged over s, h(a(s+x))
    ell=[Q(1)];h=[{zero:Q(1)}]
    for n in range(1,N+1):
        rhs={}
        for j in range(1,n+1):
            f={}
            for m,v in h[n-j].items():
                for k,w in push(m,j): inc(f,k,v*w)
            for t in range(1,j+1):
                g={}
                for k,v in f.items():
                    for i,a in enumerate(c):
                        inc(g,k[:i]+(k[i]+1,)+k[i+1:],v*a/t)
                f=g
            for k,v in f.items(): inc(rhs,k,v)
            if j<n:
                for k,v in h[n-j].items(): inc(rhs,k,-v*ell[j])
        cur={}
        for d in range(n,0,-1):
            for m,v in list(rhs.items()):
                if not v or sum(m)!=d: continue
                diag=Q(1,2**sum((2*i+1)*v for i,v in enumerate(m)))
                cur[m]=v/(1-diag)
                for k,w in push(m,0):
                    if k!=m: inc(rhs,k,w*cur[m])
        ell.append(rhs.get(zero,Q(0)))
        h.append(cur)
    L=[Q(0)]
    for n in range(1,N+1):
        L.append(ell[n]-sum((k*L[k]*ell[n-k] for k in range(1,n)),Q(0))/n)
    return L

c=[Q(3),Q(-1,2),Q(0)]
f=press(c)
m=[]
for i in range(ns):
    df=[Q(0)]*(N+1)
    for j,a in zip(range(-3,4),[-1,9,-45,0,45,-9,1]):
        if not a:continue
        cc=c[:];cc[i]+=j
        for t,x in enumerate(press(cc)): df[t]+=Q(a,60)*x
    m.append(df[1:])
rows=[[f[j],j*f[j]]+[sum(f[k]*g[j-k] for k in range(1,j+1)) for g in m] for j in range(2,N+1)]
det=Q(1)
for j,row in enumerate(rows):
    det*=row[j]
    for s in rows[j+1:]:
        c0=s[j]/row[j]
        for k in range(j,len(s)): s[k]-=c0*row[k]
print('f2 f3:',f[2],f[3])
print('det=',det,float(det))
for p in [1009,10007,65537]:
 print(p,det.numerator*pow(det.denominator,-1,p)%p)
```


## 5. A bare fiber with neither labels nor posterior probability

Here is a second inverse with **no measure at all**. Its calibration
assumption differs from (V2): the two-length metric below is exact,
with both lengths and a common multiplier unknown. This result holds
throughout the sufficiently weak window with \(P(\phi)>0\), even
where the actual sign projection is singular.

For a finite address \(w\) of length \(n\) let \(v(w)=(v_1,v_2)\)
count two kinds of steps. Allow either convention.

* Count the two individual signs.
* Count agreements and changes between successive signs. For the
  first sign, compare to any fixed dummy sign, or count it as
  one step of a fixed kind. This affects all rates by \(O(1/n)\).

In either convention \(v_1+v_2=n\), and \(v(\varnothing)=0\).
Let \(\ell_1,\ell_2>0\) have irrational ratio. The given metric
on one fiber is
\[
             d(x,x')=C\exp(-\ell_1v_1(w)-\ell_2v_2(w)),
                   \qquad w=x\wedge x',\quad x\ne x',           \tag{V9}
\]
with \(C>0\) arbitrary. These are ordinary product cylinder
distances: the first is also obtained by taking a power of
Bernoulli cylinder masses, the second by the analogous symmetric
Markov scales with a first-symbol convention. For example, given
the lengths one may choose \(a>0\) with
\(e^{-\ell_1/a}+e^{-\ell_2/a}=1\). No such probabilities are
supplied.

**Bare-fiber theorem.** Given just this unlabelled metric space,
at length-almost every \(y\in K_q\) for each fixed initial chart,
one recovers the convention, the two lengths up to interchange,
the unknown strength and heat multiplier, and the entire actual
stationary sign law. Neither the conditional law, sign sequence,
word order, depth, nominal origin of the scale, nor binary
subdivisions are supplied. The convention recovery distinguishes
individual signs from agreements and changes. It does not concern
the dummy sign or the first-symbol convention.


### 5.1. A plane inferred from the metric

Every distinct closed ball of positive diameter corresponds to
one realized prefix \(w\) with both children present. Conversely
each such split gives exactly the ball of all codes sharing that
prefix, and its diameter is the right side of (V9). Indeed the
metric is ultrametric with strictly decreasing scales at successive
digits, and two maximally separated members of a ball realize its
first split. Repetitions caused by unary levels give only one set.
We count balls as distinct subsets, even at equal diameters.
Compactness gives only finitely many at diameters bounded below.

Write \(d_B\) for each diameter and fix any one ball \(B_0\).
Take the abstract additive group
\[
          G=\langle\log(d_{B_0}/d_B): B\text{ a split ball}\rangle
             \subset\mathbb R,\qquad E=G\otimes_{\mathbb Z}\mathbb R.
\]
The log ratios are elements of \(G\); denote their images in \(E\)
by \(x_B\). Importantly the real-line realization is only a real
linear **functional** on \(E\). One retains the group before
passing to real scalars, so two rationally independent translations
are not collapsed to one coordinate.

In the hidden coordinates the group injects into \(\mathbb Z^2\)
by sending the log ratios to \(v(w)-v(w_0)\). This is well-defined
by irrationality, with no claim of a primitive sublattice. We show
below that its rank is exactly two. Consequently these hidden
coordinates induce a linear isomorphism \(E\simeq\mathbb R^2\).
For any norm in this plane define intrinsically
\[
       J(v)=\lim_{\delta\downarrow0}\limsup_{N\to\infty}
          N^{-1}\log\#\{B:\|x_B-Nv\|<\delta N\}.                \tag{V10}
\]
Use \(\log0=-\infty\). Changing the norm or the initial ball
does not affect this function.


Let \(F\) be the indicator of the first kind of step, on one symbol
or on two consecutive symbols as appropriate, and put
\[
    b(p)=\max_{\rho:\,\int F\,d\rho=p}
                 \left(h_\rho+\int\phi\,d\rho\right),
                \qquad 0\le p\le1,
\]
where \(\rho\) ranges over invariant laws. In hidden coordinates
write
\[
              \Gamma(s,t)=(s+t)b\left(\frac{s}{s+t}\right)
                       \qquad (s,t>0).
\]
On the nonempty open cone where \(\Gamma>0\),
\[
                          J(s,t)=\Gamma(s,t).                   \tag{V11}
\]
Furthermore \(J>0\) nowhere else. These assertions are about a
single level supplied to the observer.

### 5.2. Growth of the number of split balls

The function \(b\) is upper semicontinuous by entropy upper
semicontinuity and compactness, and concave by entropy affinity.
Both endpoints are negative since the endpoint laws have entropy
zero and the width potential is negative. Its maximum is \(P(\phi)>0\).
It is continuous in the interior by concavity.

For an invariant law with \(B(\rho)=h_\rho+\int\phi\,d\rho>0\),
the [empirical realization theorem (F8)](review-multifractal.md)
gives a set of generic codes on the given fiber of Hausdorff
dimension \(B(\rho)\) in distance \(e^{-n}\).
We use its support-only version throughout \(P(\phi)>0\), with the
width Gibbs input. At each of two distinct frequencies \(p\) with
\(b(p)>0\), choose a maximizing law and a generic code having
infinitely many splits. This is possible since codes with finitely
many splits are isolated in the fiber and at most countable.
The ratio \(v(w)/n\) at its split depths approaches \((p,1-p)\).
Thus the subgroup of differences cannot have rank one, proving
the asserted rank of \(G\).

For the upper count, integration over \(y\) bounds
\[
 \int\sum_{\substack{|w|=n\\ y\in T_q[w]}}
              e^{a v_1(w)}\,dy
       \le C_a \exp(nP(\phi+aF)).
\]
This uses the width upper bound, the Gibbs partition estimate and
the bounded first-symbol discrepancy for agreement counting.
By Markov and summation, for almost every \(y\) the same upper
exponential rate applies simultaneously at all rational \(a\).
Near a frequency \(p\), optimizing the bound gives
\[
       \inf_a\{P(\phi+aF)-ap\}=b(p),
\]
by the variational principle and concavity with upper semicontinuity,
including endpoints by one-sided limits. In particular for each
\(\epsilon>0\), at all sufficiently large \(n\) the number of
realized prefixes in a sufficiently small fixed neighborhood of
\(p\) is at most \(\exp(n(b(p)+\epsilon))\). This gives the upper
bound in (V11) after summing over \(O(N)\) possible lengths.
It also rules out positive growth outside the positive cone:
negative coordinates cannot occur in asymptotic count directions,
and at the origin the elementary bound \(2^n\) gives rate at most zero.

For the matching lower count take \(b(p)>0\) and first direction
\((p,1-p)\). In the generic set for a maximizing law, restrict to a
piece of Hausdorff dimension exceeding \(b(p)-\epsilon\) on which
the frequency lies in that fixed neighborhood at all depths past
a common threshold. Such pieces exhaust the generic set. At depth
\(n\) it needs at least \(\exp(n(b(p)-\epsilon))\) different words
for all large \(n\), by the Hausdorff dimension bound. The finite
binary tree to those words has exactly the number of leaves minus
one genuine splits. Each is a split of the whole fiber, and every
one after the threshold has the required frequency. For any fixed
small \(\delta>0\) the earlier depths through \((1-\delta)n\)
contribute at most
\[
               O(n)\exp((1-\delta)n(b(p)+\epsilon)).
\]

Choose \(\epsilon\) sufficiently small relative to \(\delta b(p)\).
An exponential number of splits therefore remains at depths in
\([(1-\delta)n,n]\), with the desired frequencies. The neighborhood
of \(p\) can be arbitrarily reduced before this argument. Let the
errors tend to zero and take \(n=\lfloor(s+t)N\rfloor\) to obtain
the lower bound in (V11).

### 5.3. Recovering the hidden axes and their units

The function \(J\) is known only on the observed plane. Nevertheless
(V11) determines both hidden count coordinates, up to interchange.

First, \(b\) is real analytic on \(0<p<1\). The pressure
\(a\mapsto P(\phi+aF)\) is analytic and has positive second derivative
by the variance test: \(F\) has periodic averages zero and one.
Its derivative increases from zero to one by testing invariant
laws at the endpoints and using boundedness of the other terms
in the variational principle. Legendre inversion gives analyticity.
Thus \(\Gamma\) extends analytically throughout the open positive
quadrant, including the region of negative predicted growth.

Next the boundary expansions are
\[
     b(p)=b(0)+p\log(1/p)+O(p),\qquad
     b(1-p)=b(1)+p\log(1/p)+O(p) \quad (p\downarrow0).           \tag{V12}
\]
For either counting convention, the largest entropy with frequency
\(p\) is binary entropy. For sign counts use independent signs; for
agreement counts the initial sign and the comparison string determine
all symbols, and a symmetric Markov chain with independent comparison
digits attains the bound. At a rare-sign endpoint, the width integral
differs from that on the corresponding constant orbit by \(O(p)\)
under every admissible law at frequency \(p\). Indeed for each
coordinate the probability of the rare sign is \(p\), and the
influence of that coordinate is summable by Hölder regularity.
For a rare comparison digit, shadow the constant or alternating
tail determined by the initial sign and the common comparison
type. At coordinate \(j\) a mismatch has probability at most \(jp\).
The same estimate follows by exponential variations. Use a width
representative symmetric under sign reversal, as given by the
minor formulas. This proves (V12).

Suppose two descriptions fit the observed rate function on its
positive region. In the first hidden coordinates the second is
related by some invertible real linear map \(M\). Thus
\(\Gamma_1(v)=\Gamma_2(Mv)\) on a nonempty open set. This identity
extends to the intersection of their two open cones by real analyticity
and convexity. Neither cone can have a nonzero boundary ray inside
the other one: at such a point (V12) forces a logarithmically
unbounded transverse difference quotient from the interior of one
cone, whereas the other side is analytic there. Since the cones
overlap openly, their angular intervals must coincide. Thus after
a possible interchange \(M(s,t)=(a s,b t)\) with \(a,b>0\).

At \((s,1)\) with \(s\downarrow0\) the coefficient of
\(s\log(1/s)\) in the first expression is one by (V12), and in
the second it is \(a\). Hence \(a=1\); testing at \((1,t)\) gives
\(b=1\). This fixes the units as well as the two rays. Equivalently
continue \(J\) from its positive region to the maximal open cone
and normalize its two boundary rays by these transverse singular
coefficients. Applying the real functional induced by \(G\subset
\mathbb R\) to the recovered unit vectors gives the unordered
lengths \(\ell_1,\ell_2\). No assumption that the observed lattice
contains either primitive count vector was required.

### 5.4. Distinguishing the conventions and recovering the source

In the sign convention the two endpoint widths are equal by
reflection, \(b(0)=b(1)=L_+\) where \(L_+\) is the average of
\(\phi\) on the constant-plus orbit. In the comparison convention
the endpoints are \(L_+,L_{+-}\), the latter the alternating-orbit
average. By [review-fiber §2](review-fiber.md) they have respective
derivatives at \((r,e)=(1/2,0)\)
\[
                 (2,-41/14),\qquad (2,-7/18).
\]

Since the rates agree at zero strength for every nearby \(r\),
one has \(L_+<L_{+-}\) for all sufficiently weak positive strengths.
Endpoint equality therefore identifies the first convention, and
in either case the smaller endpoint value gives \(L_+\).
The maximum of \(b\) gives \(P(\phi)\). This pressure has derivative
\((2,-1)\) at the same origin by the fair-sign average of the
first variation in (V5). Together with the row for \(L_+\)
this gives an invertible two-by-two derivative. Hence \(L_+\) and
\(P(\phi)\) identify \(r,e\) throughout a fixed sufficiently
weak window by the analytic inverse function theorem. As in §3
all word probabilities follow.

The observation in §5 discards even the posterior. The calibration
retained is exact multiplicative structure of distances with
irrational log ratio. Bounded metric distortion need not preserve
this structure. In contrast (V3) tolerates distortion (V2) but
uses the posterior. Both claims concern typical readings in the
respective models, not exclusions of a spurious exceptional
fiber of some other parameter.


## 6. Arbitrary Hölder distance cost with one scalar calibration

Return to a single unlabelled posterior and \(h_\nu>\chi_\nu\).
Now allow **any** strictly positive Hölder function \(\Lambda\)
in (V2), without specifying a family or a bound on its variation.
The only scalar calibration is its stationary mean
\(m_\Lambda=\int\Lambda\,d\nu\). For example, the promise that time
cost is normalized to have mean one is sufficient. Neither the
function nor any calibration at the other tilted laws is needed.

**Theorem.** Throughout a sufficiently weak window the ball-moment
germ (V3) and \(m_\Lambda\) determine \(r,e\) and hence the entire
stationary law. Even without \(m_\Lambda\) the germ determines the
upper integrability endpoint of the scalar projection, independently
of the unknown clock.

By [the arbitrary-cost formula](review-multifractal.md), (V4) holds
near zero. Its unique real analytic continuation \(L_{\rm an}\)
is the implicit pressure root on the whole real line. The derivative
of pressure in the root coordinate is \(-\int\Lambda\,d\mu<0\)
and strict positivity of the cost ensures existence for every
real \(t\). The continuation is determined by the exact germ.
The actual ball exponent need not equal this continuation after
freezing.

Two readings from this curve, using the calibration for the first,
are
\[
       p_1=-m_\Lambda L'(0)=h_\nu-\chi_\nu,\qquad
       s_*=\text{the positive zero of }L_{\rm an}.
\]
In fact \(P(\psi+s_* U)=0\), so \(1+s_*\) is precisely the upper
endpoint of the positive \(L^p\) range in
[FC9](fixed-chart.md). At the endpoint the density is not in
that \(L^p\) space. This endpoint identification alone uses no
calibration of \(\Lambda\).

To verify uniqueness and invertibility directly, for \(s\) on
bounded intervals the analytic function
\[
  A(r,e,s)=
   \frac{P(\psi+s U)-P(\psi)-s\int U\,d\nu}{s^2 e^2}
\]
extends over both zero factors. Indeed (V6) reduces the numerator
to the pressure remainder for the bounded Hölder perturbation
\(se C\). The second derivative of pressure at the fair law gives
\(A(1/2,0,s)=f_2=3533/2520>0\) for every fixed \(s\). Also
\(p_1=\log(2r)-e+O(e^2)=O(e^2)\) on the window. Hence
\[
             P(\psi+sU)=-sp_1+s^2e^2 A(r,e,s)
\]
is negative just after zero and positive at a sufficiently large
fixed \(s=S_0\), uniformly after shrinking the window. By strict
convexity there is exactly one positive root \(s_*\in(0,S_0)\).
The strictness follows from nonconstant periodic averages of \(U\)
by (V5), or by the pressure variance near zero and convexity.

For each fixed \(s\in[0,S_0]\) use the analytic coordinate map
\[
             (r,e)\mapsto\left(p_1(r,e),\,e\sqrt{A(r,e,s)}\right).
\]
Its derivative at \(1/2,0\) has rows \((2,-1)\) and
\((0,\sqrt{f_2})\), independent of \(s\). On one convex neighborhood
all these derivatives are uniformly close to the same nonsingular
matrix by compactness. Integration on line segments gives injectivity.
Take \(s=s_*\); the second coordinate is then exactly
\(\sqrt{p_1/s_*}\), so the data recover the two parameters even
arbitrarily close to the strict entropy threshold. This is exact
analytic identification, not a stability assertion for extrapolating
noisy moment measurements.


## 7. Removing exact distances from the bare-fiber theorem

The metric in §5 need not be exactly multiplicative. In fact its
logarithmic deviation from (V9) may be unbounded. This version uses
the independent-block construction in [review-multifractal §5](review-multifractal.md)
in addition to the variational principle.

**Local calibration theorem.** Use the assumptions of the bare-fiber
theorem except replace (V9) by a compatible metric satisfying
\[
 \begin{split}
   -\log d(x,x')&=\ell\cdot v(w)+E(w)+o(1),\qquad
                              w=x\wedge x',\\
   \max_{|w|=n,\,i=\pm}|E(wi)-E(w)|&\longrightarrow0 .
 \end{split}                                                    \tag{V13}
\]
The first error is uniform for pairs of common length tending to
infinity; the second condition is on a real function of finite words,
including unary parts. Both errors and the function are unknown.
For instance an added \(\sqrt n\) in the log distance is allowed,
and the metric need not be ultrametric. Then the same inverse
conclusions hold. The positive lengths still have irrational ratio.

### 7.1. Subsets and bounded log differences observable in the metric

First form the chain distance
\[
  d_c(x,x')=\inf_{x=x_0,\ldots,x_k=x'}
                      \max_{1\le j\le k}d(x_{j-1},x_j).
\]
This is an ultrametric here. In fact its triangle inequality in
maximum form follows by joining chains; positivity for any two
distinct points follows from the positive metric separation of
the finitely many nonempty pieces at the first separating depth.
Compactness and compatibility give that separation. The chain
metric is compatible too, since \(d_c\le d\) and the original
space is compact.

At all sufficiently deep splits the \(d_c\)-balls of positive
diameter are exactly the two-child split sets used in §5. Their
negative log diameters satisfy
\[
           L_B=\ell\cdot v(w)+E(w)+o(1).
\]
Indeed after a fixed depth the main log scale increases by at
least \(\min\ell_i/2\) per digit. The uniform error is eventually
smaller than \(\min\ell_i/10\).

Thus both child diameters are below the least cross distance, and
every exit from a sufficiently deep parent costs more than that
cross distance. For the finitely many shallow separations use their
positive minimum. The bottleneck of a chain across the split is
exactly the least cross distance, achieved using the two children
and a minimizing pair. This identifies the deep hierarchy and its
log diameters. Only finitely many other internal balls occur.

For consecutive internal balls \(B'\subsetneq B\), with no positive
diameter ball strictly between them, record \(L_{B'}-L_B\).
Let \(\mathcal L\) be the set of finite limits of these differences
along sequences tending to infinite \(L_B\). By (V13),
\[
      \mathcal L\subset
        \{\ell_1 i+\ell_2 j:i,j\in\mathbb Z_{\ge0},\ i+j>0\}.
\]
Indeed a bounded difference forces a bounded number of intervening
digits, at which scale the distortion increment tends uniformly to
zero. This is a locally finite set. At each fixed positive integer
cutoff \(T\), for a difference at most \(T\), assign its nearest
element of \(\mathcal L\), breaking ties arbitrarily. For all
sufficiently deep such edges this assigns the **true** count
increment in the hidden coordinates. To see it, there are only
finitely many possible increments in this range. Any recurring
one belongs to \(\mathcal L\), and distinct increments have distinct
values by irrationality. The finitely many remaining errors for a
fixed cutoff contribute only \(O_T(1)\) per ancestral chain. We show
next that \(\mathcal L\) generates a group of rank two and that
the omission of edges longer than \(T\) can be controlled on enough
chains. In particular it is nonempty.

### 7.2. Too many long gaps have small mass

Use one of the countable rational independent-block inputs
\(\omega\) of [review-multifractal §5](review-multifractal.md),
with block length \(l\), stationary mean law \(\rho\) and
\(B(\rho)>0\). Such inputs approximate all feasible invariant laws
in weak topology and entropy, throughout the positive-pressure
regime. Write \(\Pi_y\) for its posterior. A split depth is a
prefix length with both children present in the exact fiber.

For an integer \(K\) and a code \(z\) at its sampled \(y\), let
\(r_{n,K}\) be the proportion of \(0\le j<n\) with no split at
any depth from \(j\) to \(j+K-1\). Uniformly in \(n\) and in the
initial chart,
\[
                       \mathbb E_\omega r_{n,K}\le C e^{-cK}.    \tag{V14}
\]
For \(K\ge 4l\), take the next whole-block boundary at or after
\(j\). If there is no split, in the residual chart at that boundary
all codes at the residual reading agree for at least
\(l\lfloor K/(2l)\rfloor\) signs. Given the prefix, the new input
is exactly \(\omega\). The posterior of this word equals one,
whereas the block-projection and concentration argument for
(F10) gives loss per sign at least \(B(\rho)/2\) except on an
exponentially rare event. This estimate uses only the block
posterior itself. For bounded \(K\) enlarge the constant.
All split tests are measurable by membership in compact images.

Disintegrate (V14) and use Fatou for each \(K\). Since \(r_{n,K}\)
decreases in \(K\), for almost every \(y\) one has
\[
              \lim_{K\to\infty}\liminf_{n\to\infty}
                        \int r_{n,K}\,d\Pi_y=0 .                 \tag{V15}
\]
This is a length-almost-everywhere assertion by equivalence of the
projected block law to length, simultaneous over the countable
family. Only a subsequence of depths is needed. For each small
\(\epsilon>0\) and all sufficiently large fixed \(K\), there
are arbitrarily large \(n\) at which a set of \(\Pi_y\)-mass at
least \(1/2\) satisfies
\[
             r_{n,K}\le\epsilon,\qquad
             \Pi_y[z|_n]\le e^{-n(B(\rho)-\epsilon)}.            \tag{V16}
\]
One may simultaneously demand that step frequencies from some
fixed threshold onward are within \(\epsilon\) of \(\int F\,d\rho\).

Indeed the last two tests hold eventually almost surely by block
typicality and the conditional probability calculation of (F10).
For the first use (V15) and Markov. The block test constants can
depend on the chosen law and the common starting threshold may
depend on the reading.

For any ancestral split path inside a word passing (V16), the sum
of digit lengths of gaps exceeding \(2K\) **between splits through
depth \(n\)** is at most \(2\epsilon n+O(K)\). Each gap of \(g>2K\)
contributes at least \(g-K\) missed starts to \(r_{n,K}\), using
the starts strictly after the first split through \(K\) positions
before the second. Such contributions are disjoint. The initial
path to the first split of the entire fiber has fixed finite length.
The final unsplit interval up to \(n\) similarly has length at most
\(\epsilon n+K\). In particular arbitrarily deep bounded-gap edges
exist. Every gap of at most \(2K\) between sufficiently deep splits
has log difference at most \(4K\max_i\ell_i\), by (V13).
For the reverse bound a sufficiently deep log difference is at
most twice the maximum step length times the corresponding digit
length.

### 7.3. An intrinsic count with discarded gaps

Use \(G=\langle\mathcal L\rangle\) and \(E=G\otimes\mathbb R\)
as before. For a ball \(B\) with \(L_B>0\), follow its ancestry
from the root. Let \(x_{B,T}\in E\) be the sum of the assigned
elements at edges of difference at most \(T\), and let \(m_{B,T}\)
be the sum of the **actual log differences** at the omitted edges.
In the hidden lattice embedding, at every fixed \(T\),
\[
          \|x_{B,T}-v(w)\|_1\le C m_{B,T}+O_T(1).               \tag{V17}
\]
Here the constant part includes the initial prefix, the finite
exceptional part of the hierarchy and any assignments at shallow
depth. Each omitted deep digit costs a uniformly positive amount
in \(m_{B,T}\). Also \(L_B\asymp |w|\) at large depths.

For the rank claim take two block laws of distinct frequencies
in the open positive interval, using approximation from §5.2 of
[review-multifractal](review-multifractal.md). The same
approximation and all uses below apply in the support-only range
by replacing the surplus reference law with \(\mu_S\).
For each law choose words from (V16) and their last split through
depth \(n\). With \(K\) fixed and then \(T\) sufficiently large
compared with \(K\), the omitted differences sum to \(O(\epsilon n)+
O_T(1)\) by the gap bound. The last split depth is at least
\(n-\epsilon n-O(K)\). Let \(n\) increase, then \(\epsilon\)
decrease. Thus the real span of the lattice embedding contains both
\((p,1-p)\) directions by (V17). This proves rank two.

Replace (V10) by the intrinsic quantity
\[
 J_c(v)=\lim_{\delta\downarrow0}
    \limsup_{T\to\infty}\limsup_{N\to\infty} \frac1N
       \log\#\{B:L_B>0,\ m_{B,T}\le\delta L_B,\
                              \|x_{B,T}-Nv\|<\delta N\}.         \tag{V18}
\]
In hidden coordinates this again gives (V11) and no other
positive-growth directions. Indeed by (V17) and \(L_B\asymp |w|\),
counted words have
\(\|v(w)-Nv\|_1\le O(\delta N)+O_T(1)\) at fixed \(v\) and small
\(\delta\): first absorb the \(O(\delta |w|)\) term to bound
\(|w|=O(N)+O_T(1)\). This proves the upper estimate by §5.2.
The order of limits lets the finitely many erroneous assignments
disappear before increasing \(T\).

For the lower bound take \(v=(p,1-p)\) with \(b(p)>0\).
Fix the outer tolerance \(\delta\) and a much smaller relative
depth loss \(\delta'>0\). Approximate a maximizing invariant law
at \(p\) by one of the block laws with frequency arbitrarily close
to \(p\) and \(B(\rho)>b(p)-\epsilon\).

Use (V16) with \(\epsilon\) small relative to \(\delta'b(p)\)
and with frequency tolerance small enough for the growth upper
bound \(b(p)+\epsilon\) in §5.2. These tolerances can be chosen
separately in (V16), using a sufficiently accurate block approximation.
At the indicated arbitrarily large depths we have at least
\(\tfrac12 e^{n(b(p)-2\epsilon)}\) distinct leaves. As in §5.2
the genuine splits of this finite subtree before
\((1-\delta')n\) are exponentially fewer. All remaining splits
are ancestors of good leaves, so (V17) and the gap bound give
\(m_{B,T}=O(\epsilon n)+O_T(1)\) and coordinates within
\(O((\delta'+\epsilon)n)+O_T(1)\) of \(nv\), after including
the small frequency tolerance. For any sufficiently large fixed
\(T\) they satisfy the bounds in (V18), by first choosing the
tolerances small enough for that outer \(\delta\). Letting errors
vanish proves the lower estimate. Positive rescalings of \(v\)
follow by rounding \(N\) so its product with that rescaling is
within a constant of the chosen \(n\). This completes (V11) for
\(J_c\). The remainder of §§5.3–5.4 recovers the parameters.

In this proof there is no quantitative Diophantine separation
requirement. For each **fixed** bounded range the allowed increments
have a positive minimum separation. Passing from the observed local
differences to their limiting group before sending the cutoff to
infinity is what permits the unknown errors in (V13).
