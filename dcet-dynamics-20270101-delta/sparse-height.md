# One linear reading of the dimension rectangle

At a single positive time take any fixed nonconstant real
linear combination of the coordinates of
[the height rectangle](height-selector.md), or a binary
sensor affinely encoding that combination. Retain only that
reading and the blank. Let \(r\) be the number of heights
with nonzero coefficient plus the number of circle pairs
with at least one nonzero coefficient. The scales, dimensions
and coefficients may have arbitrary ties. The realized site
reading is bounded, as in the stationary word comparison.
It may have either sign. Equivalently one can use a sufficiently
small nonzero affine rescaling into binary probabilities on both
sides. The blank makes the change invertible on all word data.

**Theorem.** In a stationary countable directed realization,
suppose the root mean square one-step oscillation of this
one realized coordinate tends to zero off finite sets. Then
the sharp placement minimum at fixed positive spacing and
bounded jumps is \(r\), with no separate stationary tail
condition. If its decay at address \(x\) is required to be
\(O(e^{-c|x|^\beta})\), the exact feasible pairs are
\[
                         n\ge r,\qquad 0<\beta\le 2n/r .
\]
The same law holds for expected absolute one-step change
or for convergence of the coordinate to a constant at this
rate. With stationary concentration (AC2) alone the minimum
is \(r\), and with reversibility alone it is \(r+1\).

On the four-dimensional rectangle, for instance, a single
reading \(x+\cos t_1+\cos t_2\) at the rank-three member
forces directed dimension three under this oscillation
condition, even at coincident first energies. Folding each
chosen circle by reflection costs no extra coordinate.
For a fixed realization of a larger experiment, if the small
oscillation condition holds for just one nonconstant linear
combination, it forces concentration of the common stationary
law. The dimension bound then uses **all** active factors of
the larger experiment.

## 1. Exact one-clock recovery despite coincident scales

Rotate each active circle to a cosine, discard the inactive
factors, and reverse height signs as necessary. Subtract the
constant. The remaining coordinate is
\(f=\sum_{i=1}^r c_i x_i\) with \(c_i>0\). In the product
orthogonal polynomial basis indexed by
\(p\in\mathbb N_0^r\), multiplication moves by one in just
one coordinate, with positive coefficients on every allowed
edge, by parity and the univariate three-term recurrence.
Upward coefficients are bounded below by a positive constant:
for sphere dimension \(m>1\) their squares at degree \(j\) are
\[
      \frac{(j+1)(j+m-1)}{(2j+m-1)(2j+m+1)}
\]
by the normalized Gegenbauer recurrence. For a cosine the
coefficients are \(1/\sqrt2\) initially and \(1/2\) subsequently.
The step \(K\) has multipliers \(e^{-E(p)}\) where
\[
        E(p)=\sum_i a_i p_i(p_i+b_i),\qquad a_i>0,\ b_i\ge0 .
\]
The common time is included in \(a_i\). The upward energy
increments are \(\delta_i(j)=a_i(2j+1+b_i)\).

For any finite upward path from zero prescribe the successive
energy increments. Each prefix determines the multiset of
increments consumed. It has at most \(r!\) possible endpoint
indices: subtract the consumed multiset from the locally
finite union of the \(r\) full increasing progressions.
The result is a union of their remaining tails. Assign its
least member to one of the remaining factors, uniquely
determining that factor's starting index, subtract its
entire tail, and repeat. Coincident values are counted
with multiplicity.

Consequently projection to the prescribed numerical energy
after every multiplication by \(f\) costs only boundedly many
positive heat steps. Indeed there are at most \(2r\,r!\)
possible next energies on the actual current support, and
the positive distinct multipliers can be interpolated by
a polynomial without constant term. A surviving step must
be upward since all prescribed increments are positive.
Every desired path survives with nonzero coefficient and
there is no cancellation. For all endpoints of total degree
through \(M\), keep one path per distinct consumed multiset.
There are at least \(\binom{M+r}{r}/r!\) such paths, and
their final supports are disjoint because an endpoint
determines its consumed multiset. This gives order \(M^r\)
orthogonal columns at cost \(O(M)\), each at a single energy.

The sign convention here concerns only the continuum basis.
Reflecting a height preserves its measure and heat; a circle
translation changes any nonzero first harmonic to a positive
multiple of the cosine. Choose the normalized polynomials with
positive leading coefficients. Each interpolating polynomial,
although signed, acts on the candidate energies by the values
zero and one. Thus the retained amplitudes have one sign even
when many paths merge. No sign condition on hidden matrix
elements of the interpolated words is used.

## 2. Selecting the constant by the cheapest increments

Choose a fixed threshold above all first increments, away
from the progressions. Take the \(k\) increments below it,
in increasing order. This is an admissible upward path from
zero using every factor. Among all upward paths of that
length from arbitrary starts its total cost is minimal:
the increments used form a submultiset of the full union.
Equality forces the entire selected multiset since the
threshold splits no tie. In particular every first increment
of every factor must be used, so the initial index is zero.

Enforce these successive differences on the full input box
of total degree through \(M\) by testing ratios of consecutive
heat slots, as in [partial-rank §3](partial-rank.md).
At each slot only \(O(M+1)\) different ratios can occur,
since each increment depends on just one index through
degree \(M+k\). Interpolate its prescribed ratio and clear
all denominators by common heat powers, leaving strictly
positive powers at every slot. This costs \(O(M+1)\) steps
because \(k\) is fixed. The resulting list \(U\) kills
all positive input grades through \(M\), and \(U1\ne0\).
Its net shift is at most \(k\). Therefore \(U^*U1\) has
support through \(2k\) and equals \(\|U1\|^2 1\) for
\(M\ge2k\). Normalizing gives an exact constant selector.

Apply this selector on a box containing all returns of the
columns in Section 1. The alternating cut gives \(n\ge r\)
under (AC2). The stricter reversible argument needs a
sublinear selector, as explained in Section 4.
The full-factor constructions of
[height-selector](height-selector.md) give the upper bounds
by restriction. Vanishing oscillation gives (AC2) by
[O12](one-tick.md).

## 3. The sharp exponent from a single realized coordinate

Normalize the orthogonal columns of Section 1 and thin by
a constant factor until their one-step neighborhoods are
disjoint. This costs only a fixed factor since each support
has at most \(r!\) points and the original supports are
disjoint. On each input column, the upward components of
\(X=K^{1/2}M_fK^{1/2}\) have no cancellation, and the
commutator \([K,X]\) multiplies all those components by
differences of one sign, of absolute size at least
\(c e^{-C M^2}\). The coefficient of at least one input
site is bounded away from zero by the support bound.
Thus each operator is bounded below by \(c e^{-C M^2}\)
on a subspace of dimension \(\gtrsim M^r\) in the reached
space. The columns belong there because that space reduces
the heat and the mark. This works also with an arbitrary
constant subtracted from \(f\).

The self-adjoint and skew-adjoint residue tests of
[one-tick §§10,12](one-tick.md) on the reached space now
give the sorted-amplitude lower bound \(c e^{-C j^{2/r}}\)
for either quantity tending to zero. Packing gives
\(\beta\le2n/r\); boundedness of the marks handles absolute
oscillation. Conversely apply the localized low-letter
construction of one-tick §9 directly in the orthogonal
product basis. The energies dominate the squared index
radius, the degree shifts are unit, the sup norms are
polynomial by spherical addition, and the positive kernels
descend by angular averaging. These are exactly its required
estimates. The placement compression in one-tick §11 gives
the rate \(2n/r\) for every \(n\ge r\). Actual bounded marks
can first be encoded affinely by weak binary likelihoods and
decoded by the inverse affine transformation.

## 4. The reversible endpoint

The gradient algebra already has rank \(r\). In fact start
with \(F_1=f\), then put \(F_{j+1}=\Gamma(f,F_j)\) with
the time-scaled metric. Each \(F_j\) is an additive sum of
one-variable polynomials of degree \(j\) with nonzero top
coefficients in every variable. The recursion in each variable
is \(c_i a_i(1-x_i^2)\partial_{x_i}\). The top homogeneous
part of the Jacobian determinant of the first \(r\) functions
is nonzero: each permutation has its own distinct monomial,
with nonzero coefficient. Thus these functions have full
rank on a patch of the interior product of intervals.

Use the sublinear selector of [CC §§6–8](chain-cut.md)
on the grade lattice of this polynomial system. To specify
the partial-rank application, the degree space at each vector
is a single product-polynomial line. Lexicographic leading
degrees add under multiplication by the ordinary highest
term of a polynomial. The independent gradient expressions
just found generate \(\gtrsim M^r\) distinct monomials of
degrees \(O(M)\) after elimination, hence their leading
vectors span the full rational grade lattice. The grade
energies have positive definite quadratic part, and all
fixed expression multipliers have bounded shifts. On each
single input grade, the differential lists for a gradient
expression use only boundedly many intermediate energies,
so the interpolation in CC applies in the original letter
and the blank. These are the inputs to that selector,
with multiplicity one and no assumption about ambient
transitivity of the interval product. Alternatively apply
the partial-rank formulation of [review-chain §3.3](review-chain.md)
on the product of spheres with the separate degree labels,
folding a circle to its cosine ladder. Its leading label
and bounded-shift facts are precisely the ones above.
The resulting \(o(M)\)-length selector on the degree box,
combined with Section 1's exact column growth, allows the
nested-cube loss argument of CC §7 and gives \(n\ge r+1\).
