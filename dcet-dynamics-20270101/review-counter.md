# The sharp Hölder dimension of a collapsing fan

The arguments in [counter](counter.md) for the square, the infinite fan,
its finite truncations and the dimension obstruction check out. A
strengthening is possible on a **single fixed system**. On the fan with
the row-shift map used below the minimum Hausdorff dimension among
compatible metrics making \(T\) \(\alpha\)-Hölder is
\[
 1+\alpha+\cdots+\alpha^{N-1}\quad\text{for \(N\) layers},\qquad
 \frac1{1-\alpha}\quad\text{for infinitely many layers}.
 \tag{RC1}
\]
Both formulas hold at \(0<\alpha<1\). At \(\alpha=1\) the answers are
\(N\) and \(+\infty\), respectively. The finite values in (RC1) are
attained even for upper box dimension. The infinite fan is topologically
one-dimensional and has zero topological entropy throughout. Section 4
gives a planar endpoint example. Section 5 checks the separate general
position argument in [topological](topological.md).

## 1. The square and the covering inequality

In the square construction write \(a_i=2^{-i}\),
\(\delta_i=2a_i\). The four path pieces before swapping coordinates
join successively at \((0,1/2),(1/2,1/2),(1,1/2)\).
The image of each base-four parameter cell of depth \(j\) is a full
dyadic square of side \(2^{-j}\). This follows by iteration of the
four similarities, whose images tile the square at each stage.
An interval of length at most \(4^{-j}\) is contained in the union of
two adjacent closed cells, allowing either adjacent choice at a shared
endpoint. This gives the uniform exponent \(1/2\).

For the path \(p_i\) the image squares have side \(\delta_i\) and the
parameter pieces have length \(\delta_i\). On one such piece the
difference is at most \(C\sqrt{\delta_i}\sqrt{|y-y'|}\).
For \(|y-y'|\le\delta_i\), splitting once at a seam increases the
constant by at most \(\sqrt2\). At larger distances the horizontal
change is at most \(\delta_i\) and the vertical change is at most
\(|y-y'|+2\delta_i\), giving a uniform bound. In the other direction
\[
 \sup_{y,\ x\in[a_i,2a_i]}
          |p_i(y)-(2x,y)|\le\sqrt2\,\delta_i .
\]
The Lipschitz constant of the cutoff as a function of \(x\) is
\(\operatorname{Lip}(\beta)/a_i\), so the product remains bounded.
Sum across the finite seams between any two strictly positive horizontal
coordinates and pass to the limit at zero. The separate bounds give
joint \(1/2\)-Hölder continuity. The same argument permits the sawtooth
replacement on the first strip, with a constant depending on its slope.

For (C2), take any fine cover of \(E_i\) and replace the pieces by
their relative closures in the compact layer. This preserves diameters
and makes the sets of charged \(z\)-values compact. If the Hölder
constant is \(K\), for each \(z\) the images of charged pieces cover
\(E_{i-1}\) with diameters at most \(K(\operatorname{diam} U_j)^\alpha\).
For \(s<\dim_H E_{i-1}\), \(s>0\), their \(s\)-sum is bounded below
uniformly once the mesh is sufficiently small. Integrating yields
\[
 1\le K^s\operatorname{Lip}(g_i)
                 \sum_j(\operatorname{diam}U_j)^{1+\alpha s}
\]
after choosing the image mesh so that its Hausdorff content at that
scale is at least one. This proves (C2), including an infinite-dimensional
target by varying \(s\). The iteration starts with dimension at least
one. It proves the lower bounds of (RC1) in **every** compatible metric.

## 2. One fixed fan and all its exponents

Put \(C=(\{0,1\}^{\mathbb N})^{\mathbb N}\), with \(c_j\) denoting
its \(j\)-th binary row. Write \(\sigma c=(c_2,c_3,\ldots)\) and
\(u(c_1)=\sum_{m\ge1}2^{-m}c_{1,m}\). On a finite or countably infinite
collection of shrinking Cantor cones \(F_i\) joined at their apex \(o\),
take the fixed map
\[
 T_i[c,t]=[\sigma c,\min(1,2t)u(c_1)]\in F_{i-1}
 \quad(i\ge2),\qquad T(F_1)=\{o\}.
 \tag{RC2}
\]
The odd-even coding of [counter, §3](counter.md) gives precisely this
version by assigning odd digits to the binary height and even digits
to the next angular code. The \(m\)-th bit of row \(j\) then occupies
position \(2^{j-1}(2m-1)\).

A planar drawing is a union of radial intervals in disjoint closed
angular sectors of radii tending to zero. Its topology is independent
of the angular Cantor realizations, by compactness and the shrinking
diameters. It is a fan also in the continuum-theoretic sense. Away
from \(o\), a connected set has constant direction because the direction
set is totally disconnected. A subcontinuum through \(o\) contains
the full radial segment to any of its points. Otherwise a missing
intermediate point has a radial and angular neighborhood missed by
the subcontinuum. Cut there using a clopen neighborhood of its direction
in the direction set. The part beyond the missing radius in those
directions is a nonempty proper relatively clopen subset, impossible.
Thus all subcontinua are arcwise connected, their nonempty intersections
are connected, and only the apex branches. The covering dimension
argument by countably many compact truncated cones is valid. Every
orbit reaches \(o\), and the infinite map is onto.

**Finite layers.** In \(F_i\) give row \(j<i\) the ultrametric
\(2^{-k/\alpha^j}\) at common prefix length \(k\), and give the array
from row \(i\) onward, enumerated diagonally starting at that row, the
ultrametric \(2^{-k^2}\). In each case identical inputs have distance zero.
Let \(\rho_i\) be their maximum. The binary row value and the angular
shift satisfy
\[
 |u(c_1)-u(c'_1)|\le \rho_i(c,c')^\alpha,\qquad
 \rho_{i-1}(\sigma c,\sigma c')\le \rho_i(c,c')^\alpha.
 \tag{RC3}
\]
Indeed for each shifted row the exponent in its new distance is the
old exponent multiplied by \(\alpha\). The residual array is unchanged
as a sequence. At resolution \(2^{-n}\) the bounded number of specified
row prefixes have lengths \(\lceil n\alpha^j\rceil\), the residual
prefix length \(\lceil\sqrt n\rceil\). Thus the upper box dimension
of the angular space is at most \(\sum_{j=1}^{i-1}\alpha^j\).

**Infinite layers.** For \(0<\alpha<1\) one can instead use the same
ultrametric in every layer, with \(k_j\) the common prefix length in
row \(j\),
\[
 \rho(c,c')=\sup_{j\ge1}2^{-j^2-k_j/\alpha^j}.
 \tag{RC4}
\]
This metric induces the product topology. In (RC3) the first estimate
now has the extra constant \(2^\alpha\), and the second has the factor
\(\sup_{j\ge2}2^{\alpha j^2-(j-1)^2}<\infty\).
For diameter \(2^{-n}\) specify the first
\(\lceil(n-j^2)\alpha^j\rceil\) digits of each row with \(j^2<n\).
The total is at most \(n\alpha/(1-\alpha)+\sqrt n\). Hence the upper
box dimension of the angular space is at most \(\alpha/(1-\alpha)\).

**Passing to the cones.** Use the cone metric from [counter, §5](counter.md)
with the appropriate angular metric \(\rho\),
\[
 d_F([c,t],[c',t'])=|t-t'|+\min(t,t')\rho(c,c').
\]
The triangle inequality follows by comparing the intervening radius to
the smaller endpoint radius. When the intervening radius is lower, the
extra radial detour is twice the drop and the loss in angular factor
costs at most that drop since \(\rho\le1\). Otherwise the ordinary angular
triangle inequality suffices. This is a compatible quotient metric and
the cone is a Lipschitz image of the product with \([0,1]\).

Let \(m=\min(t,t')\). The difference of the two output radii is at most
\(2|t-t'|+C m\rho(c,c')^\alpha\). The angular term costs at most
\(C m\rho(c,c')^\alpha\) as well. Since \(m\le m^\alpha\), the entire
output distance is bounded by \(C'd_F^\alpha\). Scale the cone metrics
by \(R_i=2^{-i}\), and take distance through the apex between different
layers. The scaled bound is uniform since \(R_{i-1}R_i^{-\alpha}\le2\).
For points in distinct layers use the apex and
\(r^\alpha+s^\alpha\le2^{1-\alpha}(r+s)^\alpha\).

For infinitely many layers the tail starting where \(R_i\le t/2\)
fits in one ball of radius \(t\), and only \(O(1+\log(1/t))\)
layers remain. Each remaining covering cost is bounded by the
unscaled cone cost at \(t\), so the same upper box dimension holds.
For finitely many layers the maximum of their bounds suffices.
Together with (C2) this proves (RC1). The finite formulas include
\(\alpha=1\), reproducing the dimension assertion in the original
truncation. A Lipschitz metric always exists even on the infinite
fan by using a discounted orbit metric. Its dimension must be infinite.

## 3. Sharp planar drawings below the endpoint

For \(0<\alpha<1/2\) the **same** dynamical system (RC2) has a
planar realization attaining (RC1) with the ambient Euclidean distance.
Set \(\gamma=\alpha/(1-\alpha)<1\) and \(r=2^{-1/\gamma}<1/2\).
Represent each angular code by the two-branch Cantor set of similarities
\(x\mapsto rx,\ x\mapsto1-r+rx\). Codes agreeing for exactly \(n\)
bits have distances comparable to \(r^n\), by the positive gap.
The angular upper box dimension is \(\gamma\), by the level covers.

Enumerate the bits so that the first \(n\) include precisely
\(\lfloor\alpha n\rfloor\) bits of the shifted array and all others
from the first row, preserving order in both parts. Explicitly let
\(d_1<d_2<\cdots\) be the indices at which \(\lfloor\alpha n\rfloor\)
increases, with complementary indices \(l_1<l_2<\cdots\).
Place bit \((j,m)\) at \(d^{j-1}(l_m)\), writing \(d(n)=d_n\).
This is a bijection, since \(d_n>n\) and stepping backwards from an
index in its range strictly decreases the index until one of the
complementary indices is reached. The new angular distance after
shifting is at most \(r^{\lfloor\alpha n\rfloor}\), while the height
difference is at most \(2^{-(n-\lfloor\alpha n\rfloor)}\).
Both are \(O((r^n)^\alpha)\) by the choice of \(\gamma\).

Here and in the endpoint construction put the angular coordinate
\(z\in[0,1]\) of a direction in layer \(i\) at angle
\[
                  \theta_i(z)=2^{-i}(1+z/4),\qquad R_i=2^{-i}.
\]
A point of height \(t\) has radius \(R_i t\). Within that layer the
Euclidean distance is comparable, with uniform constants, to
\[
 R_i\big(|t-t'|+R_i\min(t,t')|z-z'|\big)
\]
by the chord formula. In the preceding layer the estimate following
(RC4) bounds the output distance by
\(C R_{i-1}(|t-t'|+\min(t,t')|z-z'|^\alpha)\).
Since \(R_{i-1}/R_i^{2\alpha}\le2\), this gives the uniform
\(\alpha\)-Hölder bound. For layers \(i<j\) and larger physical radius
\(b\), the input distance is at least \(c R_i b\), by angular separation,
and the output distance is at most \(8b\). Here \(b\le R_i\), so
\(b^{1-\alpha}R_i^{-\alpha}\le R_i^{1-2\alpha}\le1\).
This proves the bound across layers as well.
The same unscaled product covers as in Section 2 give upper box
dimension at most \(1+\gamma\), and (C2) forces equality.

## 4. The sharp planar exponent on a topological fan

At \(\alpha=1/2\) use a variant of the dynamics. Take a nonempty
Cantor set \(C_1\subset[0,1]\). For the Hilbert path \(P\) of
[counter, §2](counter.md) define recursively
\[
 C_i=P^{-1}(C_{i-1}\times[0,1]),\quad i\ge2 .
\]
Every \(C_i\) is again a Cantor set. It is compact and nowhere dense,
since any nondegenerate parameter interval contains a full base-four
cell mapping onto a square. It has no isolated points. At \(z\in C_i\)
take an arbitrarily small base-four cell containing \(z\). Its image
contains a nondegenerate vertical segment at the first coordinate of
\(P(z)\), so a different point of that cell is also in \(C_i\).

Use these Cantor sets as angular parameters in the planar drawing of
Section 3. If \(P(z)=(z',u)\), send
\[
                   [z,t]\in F_i
             \longmapsto [z',\min(1,2t)u]\in F_{i-1}
\]
and collapse the first fan to the apex. The within-layer and
between-layer estimates of Section 3 apply at equality using that \(P\)
is \(1/2\)-Hölder. Every target has a full preimage segment through the
two designated sections, since \(P|_{C_i}\) is onto
\(C_{i-1}\times[0,1]\). The construction therefore gives a
\(1/2\)-Hölder planar fan surjection with covering dimension one,
Hausdorff dimension two, zero topological entropy and infinite HausLip.

The fan can even have zero planar area. Choose \(C_1\) of length zero.
The image measure of Lebesgue measure under \(P\) is uniform square
area. Indeed the Riemann sums of a continuous test function on the
level-\(n\) image squares and on the corresponding parameter cells
have equal weights \(4^{-n}\) and can use corresponding sample points.
Consequently each \(C_i\) has length zero by induction. Polar coordinates
and countable additivity give the claim. Starting instead with a
positive-length Cantor set gives a positive-area fan.

## 5. Checking the general position proof

The distinct-contact argument in [topological, §§3–5](topological.md)
is sound with the stated assumptions. The following details are useful
when applying it to noninvertible maps.

* The closed rectangular pairs used for separation are disjoint **within
  each pair**. They need not form a pairwise disjoint family. In the
  density test one instead chooses pairwise disjoint compact patches
  around the finitely many distinct orbit points. If some visits use
  the same point, all the distinct indices involved there can be assigned
  to one representative time, since levels depend only on that point.
* The direction of induction matters. If compact \(Z\) avoids \(E_T\),
  then every intermediate \(T^{-j}Z\) avoids \(E_T\), by forward
  invariance of \(E_T\) itself. The actual compact image of
  \(T^{-1}Z\) is \(T(X)\cap Z\). All the fibers there have covering
  dimension zero or are absent. The compact light-fiber inequality,
  the case of the [Hurewicz theorem recalled by Dranishnikov and Levin](https://arxiv.org/abs/1112.1974)
  with fiber dimension zero, gives \(\dim T^{-1}Z\le\dim Z\).
  It would not be justified to bound the dimension of a forward
  image of a lower-dimensional compactum by the same argument.
* At each group work first on that compact patch \(U\). The finitely
  many successive level restrictions are imposed on compact subsets
  of \(U\). Simultaneously avoid the rational levels on the intersections
  of \(U\) with the countably many zero-dimensional compacta.
  Restriction to any closed subset is an open map of the continuous
  function spaces because Tietze extends perturbations without increasing
  their sup norm. Thus these are indeed residual conditions on \(U\).
  Extend the resulting perturbation by prescribing zero on all other
  already treated disjoint patches and applying Tietze once more.
  This preserves earlier restrictions of the same function. Global
  rational avoidance is imposed in the final Baire intersection, while
  this local avoidance suffices to justify each backward dimension bound.
* In the stratified version one works in compact patches inside
  \(X_i\setminus X_{i+1}\). By forward invariance a preimage within
  \(X_i\) of a compact target there misses \(X_{i+1}\).
  The argument needs no dimension bound on the inverse image of a
  point **in** the next stratum. A countable family of compact patches
  suffices for each relatively open stratum, and their perturbations
  extend to the original compactum.

The passage from exact to approximate contacts uses a real additional
hypothesis. At a repeated limiting point \(T^t x=T^{t'}x\) with
\(t<t'\), avoiding rational values on
\(\partial\operatorname{Fix}(T^{t'-t})\) forces that point into the
interior of the fixed set. Thus the two states coincide exactly for
every sufficiently close starting point. For a fixed horizon there
are only finitely many triples, so the compactness argument in (T5)
is uniform. A preperiod and period determine the entire equality
pattern after the first repeat. This justifies using the same scalar
value or comparison bit at repeated occurrences. In counting the near
positions it suffices to give the equality pattern plus one representative
triple per exceptional pair. The actual finite cover in (T7) is fixed
before the later shrinking of the intervals, so the entropy estimate
is independent of that final refinement.

**Why the boundary qualification cannot simply be dropped from (T5).**
Take \(X=[0,1]^2\), \(T(x,y)=(x,y/2)\). This map is injective. Every
separating family as in T2 has some coordinate \(g_i\) taking two
distinct values on the fixed bottom edge. Choose a rational value
\(q\) strictly between them and \(x_0\) with \(g_i(x_0,0)=q\).
For every tolerance \(\delta>0\), all three points
\[
 (x_0,y),\quad(x_0,y/2),\quad(x_0,y/4)
\]
are within that tolerance in the coordinate \(g_i\) of \(q\) for
sufficiently small positive \(y\), and are distinct. This violates the
two-contact conclusion of (T5) even though T2 holds. The example has
entropy and HausLip zero in its Euclidean metric. It isolates a failure
of the particular near-contact argument, with no negative conclusion
about extending HausLip equality to a larger class.
