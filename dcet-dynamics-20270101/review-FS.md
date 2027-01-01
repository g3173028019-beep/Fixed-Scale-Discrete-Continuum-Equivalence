# Periodic smoothing checks and the sharp zero-entropy coefficient

The HausLip dichotomy in [light](light.md) passes the checks below,
including the handling of repeated visits. The upper bound there can use
\(D+p_\partial\) in place of \(2D\), where \(p_\partial\) bounds the
dimensions of periodic fixed-set boundaries. Sections 1–2 give details.
The higher-dimensional examples in
[finite-smooth](finite-smooth.md) also pass the checks in Section 3.

**Additional result, Section 4.** For every \(d\ge2\), any finite
\(s\ge1\), and every \(\Lambda>1\), a finite-to-one surjection of the
sphere \(S^d\) of class \(C^s\) has only two recurrent points and
satisfies
\[
 h_{\rm top}(T)=0,\qquad \Gamma(T)=\log\Lambda,\qquad
 a\dim_H(S^d,D_a)\ge \frac{d\log\Lambda}{s}\quad(a>0).
 \tag{RF1}
\]
Hence the full \(d/s\) in (FS1) is necessary **already at zero entropy**.
The construction uses the direction of a returning box to distinguish
successive stages and preserves all \(d\) directions of variation. It
does not give a diffeomorphism.

## 1. The periodic and nonperiodic parameters

First fix the exact-contact functions in [light, §1](light.md).
The residual section assertion for an additional \(u\) is legitimate.
For each open dense product condition and each nonempty basic open
set in the extra variable, projection of their intersection with the
corresponding cylinder is open dense. The countable intersection allows
the choice of \(u\) to be made after the horizon and the periodic
neighborhood have been fixed.

Write \(K=N+J\) as there, \(Y=\bigcup_{j\le2K}\operatorname{Fix}(T^j)\),
and put \(p_K=\dim Y\) when \(Y\ne\varnothing\), taking \(p_K=0\)
otherwise. On \(Y\) the action really is cyclic, since
\(T^{(2K)!}|_Y=\mathrm{id}\). This holds also when \(T\) fails to be
injective on \(X\). The original full array with \((2K)!\) time slots
is equivariant. Its size may depend very rapidly on \(N\), but none
of its simplex labels are subsequently enumerated.

**The quotient and the deformation.** In the order triangulation of
the cube, any simplex has nested vertex supports of distinct cardinalities.
A coordinate permutation stabilizing it fixes each vertex. Thus the
map into one simplex on the inverse image of a sufficiently small
closed ball about its center is invariant under the simplex stabilizer.
The domain of that restriction modulo the stabilizer has dimension
at most \(p_K\). For each possible point stabilizer its exact stratum
is locally closed, hence a countable union of compacta. Inside the
stratum each point has a neighborhood disjoint from its translates
by all elements outside its stabilizer. Every compact piece can be
refined into finitely many compact patches in such neighborhoods.
The quotient on each patch is one-to-one and therefore a homeomorphism
onto its compact image. Apply the
[countable closed sum theorem](https://encyclopediaofmath.org/wiki/Dimension)
on the compact metrizable quotient.

For an \(l\)-simplex with \(l>p_K\), choose the closed ball of radius
\(r\) in the relative interior with enough room to perturb. On the
quotient, approximate the map to error \(<r/8\) in the affine span
by a partition of unity of multiplicity \(p_K+1\), with the finitely
many vertex values in general position relative to the center. Every
simplex used in this approximation misses the center, since
\(p_K+1\le l\). Use the approximation within distance \(r/4\) of the
center and splice back to the old map by distance \(r/2\). On the
splice the displacement is less than the old distance to the center.
This gives relative avoidance, keeping the map inside the same simplex.
Translate the modification by symmetry and then use equivariant radial
projection onto the next skeleton. The construction on lower faces is
unchanged until their own turn. In particular every forced coordinate
equal to 0 or 1 persists. The successive modifications need not be small
in the *array* norm, since comparison accuracy uses only those forced
coordinates.

An ordered simplex of dimension \(p_K\) yields at most \(p_K\) distinct
fractional entries. If two entries have the same value, their slots
need no independent parameters. The crucial assertion applies to the
array of **one** periodic point. For an actual length-\(K\) segment start
at the first \(t_0\) with \(G(T^{t_0}x)>0\). This starting state is in
\(V\), so one periodic point approximates every later inner entry through
time \(K-1\) simultaneously, including after any intervening zero gates.
Before \(t_0\) the inner values are unused.

**Outer and gate contacts share a budget.** With the notation there,
\(G<1\) puts the current state in the fixed closed \(E\), disjoint from
\(Y\). A fractional primitive gate \(\psi\) has limiting state in
\(u^{-1}(0)\), also disjoint from \(Y\). Take strict inner and outer
ramp widths below both \(c/4\) and \(\zeta/4\) as appropriate.
Suppose more than \(D\) relevant fractional outer entries and primitive
gate entries together persist along widths tending to zero. The horizon
is already fixed, so one can pass to \(D+1\) fixed entries and a common
limit point. Any equal state at different times between 0 and \(2K-1\)
belongs to \(Y\), excluded above. At equal times the two levels of one
index cannot both occur and the gate is a new index. Thus all \(D+1\)
pairs would be distinct at the limit. This contradicts exact-contact
avoidance. No periodic-boundary hypothesis is being used here.

## 2. Label counts including ties

Use \(D\) slots jointly for the two outer types and the primitive gate,
and \(p_K\) slots for the chosen periodic inner array. Pad unused slots
by zero. Clip every inner fractional **value** within \(e^{-bN}\) of
0 or 1 to that endpoint, using the same decision for identical values.
The cost of these choices is bounded by \(3^{p_K}\). Unlike a separate
rounding by position, this cannot split a label into unrelated values.
If the original contributing inner bit was binary and forced, the
approximating inner bit is now exactly that binary value. The total
error is at most \(2e^{-bN}\) throughout the blended and filtered output.

The named expressions for either comparison type have the form
\(zv+(1-z)w\). The gate \(z\) is an extremum of primitive values and
thus equals one of the gate slots or an endpoint. The clipped inner
value \(v\) and outer value \(w\) likewise use the corresponding
lists with endpoints. Hence there are at most
\[
 R=(D+2)^2(d+2)
\]
expressions after the clipping decisions. This same bound covers
both types together. Include a weak order of these finitely many
expressions as part of the template. In a tie use the first expression
of the tied class in a fixed enumeration. Include the endpoint
expressions even if no entry uses them. In particular a zero class is
distinguished from a strictly positive class. The number of weak
orders and clipping decisions is independent of \(N\). The order is
needed only on the parameter tuples realizing that template. To cover
them, extend the selected expressions to the whole parameter cube,
without requiring their order to continue holding outside that subset.
Each expression is 2-Lipschitz for the maximum norm. Minima, maxima
and averaging preserve this common bound.

For a window maximum of length \(L\) the set of starting indices at
which the maximum reaches a fixed ordered level is a union of translates
of \(\{1-L,\ldots,0\}\), intersected with the output range. On a block
of at most \(L\) consecutive output indices, each translate cuts out
a prefix, a suffix, the entire block or the empty set. Therefore the
complement of their union is one interval, possibly empty. This gives
at most \((L+1)^2\) choices, including ties by the weak order. The same
proof with sublevels applies to the length-\(K\) minimum forming \(G\).
Its whole output has length \(K\), giving at most
\((K+1)^{2(D+2)}\) choices once the primitive labels are ordered. For
the maxima with stride \(P\), splitting into residues uses at most
\(N/L+P\) blocks for each index, within the stated bound. These counts
do not encode an entire sequence of arbitrary fractional inputs.

On one join member and with the \(Q\) labels and weak order specified,
take the set of positions where \(Q>0\) and \(A\) is not forced to one
common binary value on this subfamily. These positions are determined
by the subfamily, so their indices need no extra code. A positive
substituted \(Q\) requires some original \(g_i>-c/3\) in its window.
Otherwise all the corresponding \(B\) inputs are forced zero even
after clipping. If a decision at \(-c\) can vary, either one candidate
is in the ramp or two candidates straddle the level. The oscillation
bound on the join member gives \(|g_i+c|\le\zeta\) for **every**
candidate there. Thus these positions satisfy (L5) on any chosen
realization. A repeat of the same point and index within \(m\) ticks
at the limiting level would be periodic with period dividing \(m!\),
contradicting the later threshold test. This leaves at most \(D\)
positions per block, at cost \(R^{D\lceil N/m\rceil}\).

**Slight sharpening.** Let \(p=\sup_{j\ge1}\dim\operatorname{Fix}(T^j)\),
replacing it by zero when the periodic set is empty. By finite closed
sums \(p_K\le p\). The preceding argument uses just \(D+p\) real
parameters. The parameter grid loss is bounded by
\((2/r)^{D+p}\) for \(r\le1\). Allowing for both array approximation
errors and the expression Lipschitz bound gives diameter at most \(6r\)
for \(r\ge e^{-bN}\), independent of the stage. The same limiting
metric therefore gives
\[
 \underline{\dim}_B(X,d_a)\le h/a+D+p .
 \tag{RF2}
\]
In particular the infimum of dimensions of compatible Lipschitz metrics,
for finite entropy and residual contact bound \(D_*\), lies between
\(D_*\) and \(D_*+p\). This is an exact infimum when \(p=0\). The [delayed proof](review-light.md) removes the loss for every periodic set.
No attainment at the infimum is implied.

In fact \(p\) in (RF2) can be replaced by
\(p_\partial=\max(0,\sup_{j\ge1}\dim\partial\operatorname{Fix}(T^j))\).
At horizon \(K\) use the smaller compact invariant periodic set
\[
 Y'=\bigcup_{1\le j\le2K}\ \bigcup_{0\le i<j}
              T^i(\partial\operatorname{Fix}(T^j)).
\]
On \(\operatorname{Fix}(T^j)\) the map is a homeomorphism of finite
order, so these images do not increase dimension even if \(T\) on \(X\)
is noninvertible. Restrict the equivariant construction and gate
neighborhood to \(Y'\). In the outer and primitive gate count now count
only **distinct point-index pairs** carrying fractional entries.
If two selected distinct pairs with the same index coalesce at a
limiting state, that state is fixed by the time difference and is
outside \(Y'\) by the gate and closed-set test. It is therefore interior
to the corresponding fixed set. The states along the approximating
sequence must be equal already, a contradiction. The original
compactness proof thus still bounds the number of distinct pairs by
\(D\). Identical state-index pairs automatically supply identical
primitive values. Neither the interval count nor the label argument
above needs their number of occurrences. When \(Y'\) is empty use
only outer bits, with the same distinct-pair argument. This proves
the claimed improvement.

The necessity proof in [light, §5](light.md) also survives the repeated
index test. The small constant perturbations are independent on disjoint
patch images for a repeated index and independent across distinct
functions at a common image. The proof needs density separately on each
compact starting patch, followed by finite intersection of open dense
conditions. It does not require one simultaneous choice of independent
translations on overlapping patches.

## 3. Independent checks on the finite-regularity constructions

**Reparametrization.** At \(s=k+\alpha\), \(0<\alpha<1\), scaled
block charts have first derivative \(O(A_p)\) and higher derivatives
through \(k\), together with the top Hölder seminorm, bounded by a
constant independent of \(p\), by first fixing \(p\) and shrinking
the spatial chart. For \(k=1\) this last statement concerns the
seminorm, leaving the first derivative sup norm \(O(A_p)\).
In the \(k\)-th derivative of a block composed with a controlled
parameter chart, each summand contains just one derivative of the
block. Thus its Hölder estimate is \(O_s(A_p)\). On a subcube of side
\(\ell\), after rescaling, Taylor subtraction through degree \(k\)
gives \(O_s(A_p\ell^{k+\alpha})\) even for the top seminorm, since the
subtracted \(k\)-th derivative is constant. The degree-\(k\) graph can
be parametrized through \(k+1\) derivatives by
[Binyamini and Novikov, Theorem 1](https://arxiv.org/pdf/2009.02082#page=1).
On a bounded convex parameter cube this bounds all needed Hölder
seminorms. Consequently the exponent in (FS1) is \(d/s\) for fractional
orders as well. At \(s=1\) controlling only Lipschitz constants on the
subcubes suffices. In particular the term \(d\Gamma/s\) can be kept
through the block limit.

**Two recurrent points on the torus.** In (FS8) the vertical lift is
strictly increasing in \(y\) for each fixed horizontal tuple and fixes
the two endpoints. The drifting points in the open lift cannot recur,
even if their limit is the identified endpoint. If a point at zero
height is recurrent, all its forward images are recurrent. A coordinate
equal to \(c\) is sent to zero and stays there on every later nonnegative
height, precluding recurrence of that point. Thus a recurrent orbit at
height zero must stay in the small expanding intervals in all coordinates.
There is no modular wrap there, since \(\Lambda b=1/4\). This forces
the horizontal tuple to vanish. At the endpoint the strict contraction
leaves only the origin recurrent.

The active strips have disjoint height supports even though their
horizontal intervals can overlap. In fact \(s_n\le Cn^2\) bounds
the neighboring height gaps from below by \(c'n^{-4}\) and the
distance to zero by \(c''n^{-2}\), uniformly for a sufficiently large
starting index. The drift \(D\) vanishes at every active point, so
the target height fixes the input height uniquely in the active case.
At this height the horizontal scalar functions have only finitely many
analytic pieces. At their interior joins the cosine is one because
\(K_n\) is divisible by four. The minus sine and the strictly negative
derivative of \(F\) there ensure a nonzero derivative even when the
pulse amplitude is small. The two outer joins retain the negative
derivative of \(F\) alone. Thus a level cannot accumulate at an
analytic-piece boundary. Inactive points with \(\kappa=1\) use the
opposite order of solution, horizontal first, then vertical. Taking
the union of these two finite sets is valid even if both cases occur
over the same output.

On a selected branch in (FS9), the scaled normal error
\(O(\Lambda^n e^{-n^8/4})\) is \(o(w_{n+1})\). The margin of the
sine endpoints beyond the next interval is
\((\sqrt3/2-1/2)w_{n+1}\), so the trimming is valid. After the pulse,
a target \(u\in I_{n+1}\) is reached from \(\Lambda^{-n}u\) in \(n\)
steps with all intermediate inputs at most \(u/\Lambda<b\). Thus
the vertical coordinate follows exactly the selected clock orbit.
The derivative at the first fixed point is
\(\operatorname{diag}(\Lambda I,1)\), and at the second the horizontal
block contracts with the other entry one. All cross terms vanish at
these fixed points. The maximizing empirical measure argument for
\(\Gamma=\log\Lambda\) follows from recurrence and compactness.

**Invertible example.** The flow need only be prescribed on collars
of the square and a simple joining arc. A tubular extension agreeing
on the two collars can be multiplied by a cutoff after gluing. Additional
equilibria elsewhere cause no entropy problem. At a recurrent regular
point the flow vector is sent to the flow vector at each iterate.
Its upper bounded norm and recurrence give exponent zero wherever the
exponent exists. A positive-entropy ergodic measure would require a
positive and a negative exponent by applying Ruelle's inequality in
both time directions. This cannot occur with the zero direction on a
surface. Theorem 2 in [Young, *Entropy in Dynamical Systems*](https://math.nyu.edu/~lsy/papers/entropy.pdf#page=3)
is the variational principle and Theorem 5 on page 4 is Ruelle's
inequality. The \(C^2\) hypothesis of that presentation applies to the
smooth base flow. The full skew product uses only invariance of its
projection to the circle and equality to the base on the limiting fiber.

On the chosen interval \(X(x,0)=0\) forces \(\partial_x X=0\).
Invertibility gives a nonzero \(\partial_y X\), of constant sign
after shrinking. In the crossing estimate both
\(\Lambda^n\kappa^{n-1}\) and
\(\Lambda^n(\kappa^{n-1}+\Lambda^{-n})^2\) tend to zero. The endpoint
crossing is therefore uniform over the vertical interval. Passage to
a subpath by first and last times requires no monotonicity of the
intervening path. After trimming, both coordinates stay in the linear
square through time \(n\), giving the required bound \(\kappa^n\)
in the next rectangle. With a common clock the product subpaths can
be chosen independently in each factor.

In all these trees it is enough that children be separated at the
stage time. At any fixed depth their preimage cylinders are compact,
pairwise separated and finite in number. A weak limit assigns the
prescribed masses to them, for example by continuous functions that
are one on one cylinder and zero on all the others at that depth.
The gap scale has negative logarithm \(an^2/2+O(n+\log n)\), while
the negative log mass is \(l(\log\Lambda)n^2/(2s)+O(n\log n)\).
The adjacent log scales have ratio tending to one. This verifies
the passage to the Hausdorff estimate in (FS5).

## 4. A finite-to-one example with \(d\) independent choices at zero entropy

Keep the notation of [finite-smooth](finite-smooth.md) for the
discounted metric \(D_a\) from the round metric on the sphere,
\(\Gamma(T)\), and the convention for \(C^s\), \(1\le s<\infty\).
The following construction proves (RF1). There is no extra clock
coordinate. The successive stages approach one direction in a plane
inside the sphere chart, with a strictly decreasing angular ratio at
every modified point.

**The background map.** Use the one-point compactification
\(S^d=\mathbb R^d\cup\{\infty\}\) in stereographic coordinates. Let
\(e_i\) denote the coordinate vectors and put \(c=e_1\).
Choose
\[
 0<R<\min(1/8,(1-\Lambda^{-1})/4),\qquad
 M>\max(s+2,d+2)\quad\text{an integer}.
\]
Write \(B=B(c,R)\) and define
\[
 \begin{split}
 \beta(x)&=(R^2-|x-c|^2)_+^M,\\
 H(x)&=\exp\big(-\beta(x)/|x-c|^2\big)\quad(x\ne c),\qquad H(c)=0,\\
 F_P(x)&=\Lambda H(x)\big(x+\beta(x)(-e_d+P(x))\big).
 \end{split}
 \tag{RF3}
\]
Here \(P\) is a vector polynomial of degree at most \(d+1\) with
\(\sup_{\overline B}|P|<1/4\), to be chosen later. These formulas
are \(C^s\), real analytic on \(B\setminus\{c\}\), and flat at \(c\)
in the case of \(H,F_P\). At the boundary of \(B\) the formula agrees
with the dilation \(\Lambda x\) through all derivatives of order at
most \(M-1\). The map is that dilation everywhere outside \(B\).
In the inversion chart at infinity this is dilation by \(1/\Lambda\).

On the half-space \(x_1>0\) put \(\theta(x)=x_d/x_1\).
When \(x\in B\setminus\{c\}\), \(F_P(x)\) has positive first coordinate,
and
\[
 \theta(F_P(x))-\theta(x)
 =\frac{\beta(x)(-1+P_d(x)-\theta(x)P_1(x))}
        {x_1+\beta(x)P_1(x)}<0.
 \tag{RF4}
\]
The assumption \(d\ge2\) is used here. The denominator is bounded
away from zero and \(|\theta(x)|<1/7\) in \(B\).

**Inserting the choices.** For \(n\ge n_0\) put
\[
 c_n=c+n^{-1}e_d,\qquad w_n=n^{-4},\qquad
 B_n=c_n+w_n[-1,1]^d,\qquad
 K_n=4\left\lfloor\frac{\Lambda^{n/s}}{4n^8}\right\rfloor .
\]
For large \(n_0\) the boxes have disjoint closures inside \(B\)
and accumulate only at \(c\). Let \(\chi\) be a nonnegative
\(C^M\) piecewise polynomial on \(\mathbb R\), equal to one on
\([-1/2,1/2]\), zero outside \([-1,1]\), and at most one. Such a cutoff
is obtained by integrating and normalizing a polynomial proportional to
\(t^M(1-t)^M\) on a rescaled transition interval, then reflecting.
For \(v_n=(x-c_n)/w_n\), with the sine taken coordinatewise, put
\[
 \begin{split}
 U_n(x)&=\Lambda^{-n}
       \left(\prod_{i=1}^d\chi(v_{n,i})\right)
       \big(c_{n+1}+2w_{n+1}\sin(2\pi K_n v_n)\big),\\
 T(x)&=F_P(x)+\sum_{n\ge n_0}U_n(x),\qquad T(\infty)=\infty .
 \end{split}
 \tag{RF5}
\]
As in (FS9), the norm of \(U_n\) in \(C^s\) is at most
\[
 C_s\Lambda^{-n}\left(n^4(1+K_n)\right)^s\le C_s' n^{-4s}.
\]
For nonintegral \(s\) this follows by interpolating the adjacent
integer derivative estimates via the minimum of a sup bound and
a Lipschitz bound. The series converges in \(C^s\), and its first
derivatives vanish at \(c\). On \(B_n\), uniformly in all allowed
polynomials,
\[
 \sup_{B_n}|F_P|\le C e^{-c_* n^2},\qquad c_*>0 ,
 \tag{RF6}
\]
since \(\beta\) stays bounded below near \(c\). Increase \(n_0\) as
needed throughout. The constants may depend on \(s,\Lambda,d,R\).

**Recurrence, growth, surjectivity.** On \(B_n\), the ratio \(\theta(x)\)
is \(1/n+O(w_n)\) while the ratio of the vector in parentheses after
the cutoff in (RF5) is \(1/(n+1)+O(w_{n+1})\). This is a strict decrease
since \(n^{-4}=o(n^{-2})\). Both first coordinates are positive whenever
the corresponding summand is nonzero, so the ratio of the sum in
(RF5) is a weighted average of ratios. Thus \(T\) decreases \(\theta\)
strictly on \(B\setminus\{c\}\), and preserves it outside \(B\) in
the right half-space. The point \(c\) goes directly to zero.

A finite point with \(x_1>0\) cannot recur if its orbit has a strict
drop, by continuity of \(\theta\) at that point and monotonicity
thereafter, or if its orbit ever reaches \(c\). Without such a visit
to \(B\) its orbit is a pure dilation. On the complementary half-space
the map is also a pure dilation. Thus the only recurrent points are
0 and \(\infty\), both fixed. The variational principle gives zero
entropy. For the growth rate apply the maximizing empirical measure
argument of [finite-smooth, §3](finite-smooth.md) to
\(\log\max(1,\|DT\|)\). Its two values at the possible supports of
ergodic invariant measures are \(\log\Lambda,0\). The derivative at
zero attains \(\Lambda\) in every direction. This proves
\(\Gamma(T)=\log\Lambda\).

The map is onto. Write \(T(x)=\Lambda x+E(x)\) in the finite chart.
The perturbation \(E\) is bounded and compactly supported. For each
finite \(y\), \(x\mapsto(y-E(x))/\Lambda\) maps a sufficiently large
closed ball about zero into itself. A Brouwer fixed point supplies a
preimage. The point at infinity is fixed.

**A finite-fiber choice of \(P\).** This step rules out fibers that
could be continua in the transition regions of the inserted boxes.
On \(B\setminus\{c\}\) the formula is locally one of finitely many
real analytic expressions
\[
                   Q(x)+b(x)P(x),\qquad b(x)=\Lambda H(x)\beta(x)>0 .
 \tag{RF7}
\]
Here \(Q\) is independent of \(P\). For each pulse take each polynomial
piece of its cutoff, including the zero piece, and extend that expression
analytically throughout the punctured ball. In all there are countably
many such \(Q\)'s. We show that a common arbitrarily small polynomial
\(P\) makes every expression have only locally discrete levels.

Fix \(Q\), a coordinate \(i\), and \(m=d+1\). Parametrize a possible
regular arc through \(x\) by its \(i\)-th coordinate,
\(\gamma_i(t)=x_i+t\). Include as variables the first \(m\) derivatives
of every other component at zero. These variables and the base point
have total dimension \(d+(d-1)m\). For constancy of (RF7) along such an
arc it is necessary that
\[
 \frac{d^j}{dt^j}\big[(Q+bP)(\gamma(t))\big]_{t=0}=0
                         \quad(1\le j\le m).
 \tag{RF8}
\]
There are \(dm\) scalar equations. Their differential in the polynomial
coefficients alone is onto. Vary a single output coordinate by the
polynomials \((X_i-x_i)^j\) for \(1\le j\le m\), where \(X_i\) denotes
the polynomial variable. The resulting matrix in that coordinate is
triangular with diagonal \(j! b(x)\ne0\).

Consequently, if the polynomial parameter space has dimension \(b_0\),
the solution manifold in the full product of polynomial coefficients
and arc variables has dimension \(b_0+d+(d-1)m-dm=b_0-1\). Its projection
to coefficient space is null, by countably many smooth charts and the
dimension bound. Take the union of the null sets over the finitely many
choices of \(i\) and countably many \(Q\)'s. Outside it no expression
can be constant on a regular arc. This excludes an accumulation point
of any level inside \(B\setminus\{c\}\). Indeed the punctured level
of one analytic expression at such a point would contain a nonconstant
analytic arc by [Ruiz, Curve Selection 7.2](https://www.numdam.org/article/PSMIR_1986___4_29_0.pdf#page=13).
A regular point on that arc gives the forbidden jet after using one
coordinate as parameter. At an interface the locally finite family of
analytic extensions permits passage to a subsequence using just one
expression.

Choose \(P\) outside this null set and within the prescribed sup bound.
At \(\partial B\) the derivative is \(\Lambda I\), so accumulation
there is impossible by local invertibility. A level accumulating at
\(c\) would have to be zero by continuity, whereas every point of
the punctured ball has positive first output coordinate. At infinity
the dilation formula is locally invertible. Compactness now proves
that every fiber is finite. The construction makes no uniform bound
on those finite cardinalities.

**The full \(d\)-dimensional tree.** In each \(B_n\) select the product
subboxes given in normalized coordinates by
\[
 |v_{n,i}-j_i/K_n|\le1/(6K_n)\quad(1\le i\le d)
\]
for all integer vectors \(j\) whose entire subbox lies in
\([-1/2,1/2]^d\). There are at least \((c_2K_n)^d\) of them and distinct
subboxes are separated by \(2w_n/(3K_n)\) in at least one coordinate.
The ordinary Riemannian distance has the same lower bound up to a fixed
factor on the compact chart being used.

Each subbox supplies all of \(B_{n+1}\) under \(T^{n+1}\).
For a prescribed \(y\in B_{n+1}\), solve \(\Lambda^n T(x)=y\)
on this subbox. The formula
\[
 v_{n,i}\longmapsto
 \frac{j_i}{K_n}+\frac1{2\pi K_n}
     \arcsin\left(
     \frac{y_i-c_{n+1,i}-\Lambda^n F_{P,i}(c_n+w_n v_n)}
         {2w_{n+1}}\right)
\]
defines the \(i\)-th component of a continuous self-map of the normalized
subbox. Indeed by (RF6) the absolute argument is at most
\(1/2+o(1)<\sqrt3/2\). At a Brouwer fixed point the sine identities,
with cutoff one, give the desired equation. For all \(y\in B_{n+1}\),
the points \(\Lambda^{-j}y,\ j\ge1\), are outside \(B\) once \(n_0\)
is sufficiently large, since \(\Lambda^{-1}<1-4R\). The subsequent
\(n\) steps are therefore the pure dilation and reach \(y\) exactly.

Intersect each subbox with the preimage of \(B_{n+1}\). The result
is compact and maps onto that whole next box, so all later branch
choices lift successively, without requiring a continuous inverse
branch. Use (FS4)–(FS5) with \(l=d,\ m=1\).
This proves (RF1) simultaneously for all positive \(a\).

Together with the upper bound (FS1), (RF1) implies
\[
 \lim_{a\downarrow0}a\dim_H(S^d,D_a)
 =\lim_{a\downarrow0} a\,\overline{\dim}_B(S^d,D_a)
 =\frac{d\log\Lambda}{s}.
 \tag{RF9}
\]
For the original smooth background metric, this same number is the
infimum of the dimension–log-Lipschitz product over all positive
discounts, by the last identity of [finite-smooth, §5](finite-smooth.md).
The derivative at the fixed origin gives
\(\operatorname{Lip}_\rho T\ge\Lambda\). Above the logarithm of that
Lipschitz constant the metric returns to \(\rho\), whose product is
at least \(d\log\Lambda\). Below it the lower bound is (RF1), with the
limiting upper bound supplied by (RF9).

By contrast the map is finite-to-one and the periodic point set has
only two points. Thus [topological, Theorem T3](topological.md) gives
HausLip zero with arbitrary compatible background metrics. This
separation is achieved on a sphere, in dimension two as well as in
higher dimensions.
