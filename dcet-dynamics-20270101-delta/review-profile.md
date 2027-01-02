# Independent check of homogeneous slices and the Heisenberg construction

I find the two homogeneous-space theorems and the exact Heisenberg
intercepts in [profile.md](profile.md) valid, conditional for the
intrinsic upper bound on [Theorem C](caps.md). In particular no
smooth or uniform-in-scale perturbation of the zeros is needed.

## Homogeneous charts

The local coordinates \(x\exp v\) have a uniform chart radius by
compactness and the inverse function theorem at the zero section.
The displacement update is \(B=\operatorname{Ad}_{c^{-1}}dA_e\),
including the indicated inverse on \(c\). Choosing a small logarithm
ball whose image under one multiplication by \(B\) remains inside
the injectivity domain justifies unwrapping all the small orbit
displacements. The same argument works for a product chart
\(\exp v\exp w\) using the two invariant blocks. In particular,
projection to the first coordinate after a small right multiplication
by the local subgroup is unchanged. It suffices to take the original
box small relative to the larger chart. For the area estimate one
may explicitly intersect \(B_F^{-n}\mathbb B_C\) with the fixed small
chart ball before applying the uniformly Lipschitz projection. This
avoids any need for the whole ellipsoid to lie in the chart.

The discounted ball estimates use the fast determinant at time
\(\lfloor\log(1/r)/a\rfloor-O(1)\) for the upper volume bound.
For the inscribed product of small balls the polynomial loss absorbs
all Jordan factors, including those exactly at the cap. Nilpotent
directions have only finitely many nonzero updates. The two-sided
version separates the fast positive and negative summands, so the
determinant factors multiply. These arguments prove the Riemannian
discounted box and Hausdorff dimensions even when the middle space
is not integrable.

## Horizontal zeros

In the symmetric coordinates of §2 a horizontal line through
\((x,y,z)\) in direction \((u,v)\) is
\((x+tu,y+tv,z+t(xv-yu)/2)\). It is a Euclidean line. Vertical cube
faces are never characteristic and a constant-\(z\) face has at
most the single characteristic point \(x=y=0\). The generic
piecewise affine approximation can therefore avoid all excluded
face points and edges and has only transverse face zeros. Each such
zero has degree \(+1\) or \(-1\), and on one cube the degrees sum
to zero by the punctured-sphere relation. The perturbation remains
uniformly small since only cubes with a zero of the approximant
are changed and its oscillation there is small.

The horizontal commutator of increments \(r,s\) in the two directions
changes the central coordinate by \(rs\). Arbitrarily small steps
thus correct the small central discrepancy after matching nearby
horizontal coordinates. The reachable classes in the open cube are
open and their complements open, so there is one class. Short inward
segments meet the noncharacteristic punctures transversely. A finite
union of these compact polygonal paths meets the boundary precisely
at the prescribed endpoints. Near each endpoint only its own segment
is present. Possible crossings or shared subsegments in the interior
cause no obstruction.

In the phase construction the ambiguity of the total signed solid
angle is a multiple of \(4\pi\). Exponentiation with the factor
\(i/2\) therefore gives a single phase on the loop complement.
At a point off the loop there is an avoiding cone apex. For each
edge not collinear with that point exclude its spanning plane with
the point. For an edge collinear with the point but not containing
it, a noncollinear apex already works. On a simple segment a small
transverse meridian crosses a single cone triangle once for a generic
apex, giving a jump of \(4\pi\) in magnitude and degree one in
magnitude. Straight continuations into the exterior can be merged
with the inward segments into single edges to place the boundary
punctures in their interiors. Reversing the polygon reverses both
degrees, which are opposite on the boundary. Other paths have zero
degree there.

After division by the product phase the boundary argument lifts to
the real line since the puncture circles generate first homology.
It can be unbounded near a puncture, but real-valued Tietze extension
applies on the metric space \(C\setminus A\), where the punctured
boundary is relatively closed. The independently extended modulus
vanishes on \(A\) and is positive away from it. It forces continuity
even at multiple crossings without any control of the phases there.
This verifies the horizontal zero-set lemma including the cases of
zero punctures and intersecting paths.

## Entropy and the invisible term

The disjoint half-radius Bowen balls at a planar zero set lie in an
ordinary \(O(e^{-bn})\) tube. Comparing with their volume
\(\asymp e^{-2sn}\) gives exponent \(c+s\). Horizontal segments cost
at most \(c\) by the uniform derivative bound on the horizontal
plane. The small-box projection to \(y\) for the two-slot lower bound
is unaffected by the central cross term in the group law. Opposite
face separation forces the full interval under perturbation, costing
at least \(c\) even for variable lengths. The one-slot lower bound
uses the transverse area estimate of the local subgroup chart, which
is essential since the naive \((y,z)\) projection need not have the
same area bound.

Consequently the four intercepts are \(2s,c+s,c,0\). The midpoint
of \(a+c+s\) and \(3a\) equals \(2a+c+b/2\), strictly larger than
\(2a+c\). Thus the term with slope two never appears in the maximum,
and the discrepancy with the smooth discounted metric is strict
precisely for \(c<a<s\). The computation concerns the intrinsic
Hausdorff optimum. The fixed-length costs of the individual
horizontal perturbations alone do not prove that the intrinsic box
optimum agrees with it.
