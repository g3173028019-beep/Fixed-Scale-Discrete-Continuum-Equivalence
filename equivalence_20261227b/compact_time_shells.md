# A one-step sparsity threshold for products of curved rank-one spaces and flat tori

27 December 2026. The earlier [curved-shell argument CS](../dimensions_20261227/curvature_shells.md) forces uniformly finite joint support under \(o(k^{d+1})\) ball growth. Here the conclusion extends to **\(o(k^{d+2})\)**. This includes the first admissible Euclidean dimension \(d+1\). The key is to vary the total time as well as the relative radial weights, and to use a triangular choice of tests rather than interpolate all neighborhoods simultaneously.

## 1. Statement

Take the hypotheses and labels of CS. The source is a finite product of round spheres of dimension at least two, real, complex or quaternionic projective spaces of real dimension at least two with metrics from the unit sphere, and an optional flat torus of dimension \(p\) with any positive cometric. All factors can be independently scaled. Write \(d\) for the total real dimension. The retained band includes the standard degree-one coordinate or projector probes on each curved factor, the real and imaginary phase pairs of a frequency basis on the torus, and the unit. Use a single positive heat step \(K\), any fixed elementary spacing, and the full positive-gap comparison with bounded representatives. In fact only the row propagation identities of CS are needed.

A joint level specifies a degree \(j_i\ge0\) on every curved factor and one lattice frequency \(q\in\mathbb Z^p\) on the torus. Its component inside a given angular eigenspace can be arbitrary. Let \(S_x\) be the set of joint levels where the site row \(h_x\) has a nonzero projection.

**Theorem CTS.** If \(\sup_x |S_x|=\infty\), then
\[
                    \sup_x |B_k(x)|\ge c k^{d+2}
                   \qquad\text{for all sufficiently large }k .
 \tag{CTS1}
\]
In particular every one-time comparison on a separated Euclidean set with bounded jumps in dimension \(n\le d+1\) has uniformly bounded energy support at every site. At matching dimension \(d\) the old obstruction CS already precludes a model. At \(d+1\) this is a genuine extra restriction on every model. With a holding floor, [DI](degree_times_interval.md) now provides a common mixed-time interval on the same sites, possibly at later times. In dimension four this applies in particular to \(S^4,\mathbb{RP}^4,\mathbb{CP}^2,S^2\times S^2,S^2\times\mathbb T^2\), with the indicated observations. No inference is made for an arbitrary metric or for projections omitting entire factors.

For a single curved factor the argument for the new growth power is elementary using the functions already computed in CS. For several curved factors we use analytic cell decomposition and the differential theorem of Ax, stated with sources in Section 3. The inputs are unconditional results about real exponential functions and their analytic germs.

## 2. Available scalar tests on joint levels

Use the real quantities of CS on each curved factor. To distinguish the scale of that factor from a row function, write \(\tau_i>0\) for its constant denoted by \(h\) there. Put
\[
 s_i=2j_i+c_i,\qquad z_i=e^{\tau_i s_i},\qquad
 L_i=s_i^2,\qquad Z_i=z_i+z_i^{-1},\qquad
 X^w(q)=e^{2D(q,w)} .
\]
Here \(c_i>0\) is the fixed degree offset, and \(D\) is the time-scaled torus form. Omit absent coordinates. The common heat multiplier is
\[
       U=\exp\!\left(-D(q,q)
                -\tfrac14\sum_i\tau_i(s_i^2-c_i^2)\right).
 \tag{CTS2}
\]
For any fixed \(C\), the span of length at most \(C'k\) words acting on a row contains all the diagonal tests
\[
           H_k\,U^b\, X^w
                        \prod_i L_i^{a_i} Z_i^{l_i} ,
          \qquad 0\le b,a_i,l_i\le Ck,\quad
                              \|w\|_\infty\le C k^2 ,
 \tag{CTS3}
\]
where \(H_k\) is common to the tests and nonzero at every joint level. The constants can depend on the fixed source and \(C\).

Indeed CS Section 3 gives \(L_i,Z_i\) as fixed rational functions of four scalar variables \(\mu_{i,1},\ldots,\mu_{i,4}\), with no zero denominators on the degree sequence. Clear the denominators using one common power \(O(k)\) on each factor. The resulting polynomials in the \(\mu\)'s are realized with a common heat power of length \(O(k)\), separately padded on each factor as in CS. A torus word of length \(O(k)\) returning to its initial frequency gives each \(X^w\) through the stated range with a common additional heat power and a nonzero scalar. To see this one can use the zero-displacement weighted schedules of [CE Section 2](compact_equality.md), independently in each coordinate. The other factors merely acquire their heat power. Concatenating and allowing \(b\) further idle steps proves (CTS3). Larger fixed degree multiples and finite products of tests have the same conclusion after increasing \(C'\) and replacing \(H_k\) by the common resulting factor.

One can isolate a prescribed value of any chosen label coordinate from all other values within \(2k\) of it using these tests. For a curved coordinate use an ordinary polynomial in \(L_i\) with zeros at all other degrees in the interval, since \(s_i>0\). For the torus, which is treated as **one** label coordinate, interpolate on the integer sup-norm cube of radius \(2k\) about the target \(q_0\) using \(X^w\), \(\|w\|_\infty\le2k\). After nonzero column rescaling the matrix is
\[
             (e^{2D(q',w)})_{\|q'\|_\infty,\|w\|_\infty\le2k}.
\]
It is strictly positive definite. The power series gives a sum of positive multiples of symmetric tensor Gram matrices in the \(D\)-inner product. A null combination would vanish against all polynomials on a finite list of distinct points, impossible by polynomial interpolation. These isolation tests are required only inside the stated windows. No infinite spectral projection is implemented by a word.

## 3. Three powers of diagonal rank on varying curved slices

Fix the complementary labels and allow a nonempty collection \(I\) of curved degrees to vary. First keep the torus fixed as well. For each fixed \(k\), on any sufficiently large set of distinct \(I\)-tuples the polynomials of total degree at most \(k\) in
\[
                (L_i,Z_i)_{i\in I},\quad U
 \tag{CTS4}
\]
have evaluation rank at least \(\binom{k+3}{3}\). The necessary cardinality bound may depend arbitrarily on \(k\), but is independent of the fixed complementary labels. The latter only rescale \(U\) by a common nonzero constant.

For \(|I|=1\), the indicated monomials are linearly independent as functions of \(s>0\). They expand into exponential polynomials with polynomial amplitudes and exponents \(A s^2+B s\). Distinct powers of \(U\) give distinct quadratic coefficients and the highest power of \(Z\) gives a unique highest linear coefficient for that power of \(U\), with a nonzero polynomial in \(s^2\). A nonzero sum having a bounded list of distinct exponent pairs and bounded amplitude degrees has a uniformly bounded number of real zeros. Divide by one exponential, differentiate one more time than the degree bound, and use Rolle's theorem and induction on the number of terms. The other terms retain nonzero polynomial amplitudes because the exponent differences have a nonzero derivative polynomial. This proves the rank assertion in this case.

For general \(I\), if the rank were smaller, for **every triple** of coordinates in (CTS4) a nonzero polynomial of degree at most \(k\) in that triple would vanish on the tuples. Choose real coefficients, as the evaluation matrix is real. The simultaneous zero set of these polynomial tests in the real domain \(s_i>0\) is definable in the o-minimal structure \(\mathbb R_{\mathrm{an},\exp}\). Its defining family uses a fixed finite list of real parameters at each fixed \(k\). We use analytic cell decomposition for that structure, recalled in [van den Dries and Miller, *Extending Tamm's theorem*, p. 9 of the PDF](https://aif.centre-mersenne.org/item/10.5802/aif.1438.pdf#page=9). It has two consequences here. An infinite fiber contains a nonconstant real analytic arc locally, and if all fibers are finite then their cardinalities are uniformly bounded. For the second consequence apply cylindrical decomposition with the parameters first. Each nonempty fiber of a cell must then be a singleton, since an interval coordinate would give an infinite fiber. Restrict the parameter domain so that each polynomial is nonzero as a formal polynomial.

On a nonconstant real analytic arc, the field of complex meromorphic germs generated by the functions in (CTS4) would have transcendence degree at most two. Otherwise three of the listed generators are algebraically independent. Adjoining \(s_i,z_i\) does not change that degree, since their squares or reciprocal sums are already known. But among
\[
              (\tau_i s_i)_{i\in I},\qquad
                     -\tfrac14\sum_{i\in I}\tau_i s_i^2
\]
two functions are rationally linearly independent modulo constants. If the first list already has rank at least two this is immediate. Otherwise all \(s_i\) are affine functions of one nonconstant real parameter function, and the last expression is a quadratic with nonzero leading coefficient by positivity of the \(\tau_i\)'s. This makes it independent modulo constants of that linear function.

The two chosen functions and their exponentials belong to the algebraic extension just described, up to fixed nonzero scalar factors in the exponentials. The one-derivation theorem of Ax, in the form [(SD) in Kuhlmann, Matusinski and Shkop, p. 1](https://arxiv.org/pdf/1204.0498#page=1), says their transcendence degree is at least three. Indeed use the complex Laurent series field in a local analytic parameter with the usual derivative. Its constants are \(\mathbb C\), and independence modulo constants means precisely rational independence of the two derivatives. This contradiction rules out every nonconstant arc. The uniform cardinality bound then proves the assertion for (CTS4).

### One varying curved degree and a varying torus coordinate

Suppose on the selected tuples both one curved \(s_i\) and one \(X_j=e^{2D(q,e_j)}\) take pairwise distinct values. On every sufficiently large such set the tests (CTS3) have rank at least \((k^2+1)(k+1)\), ignoring their common nonzero factor. In fact consider the separate rectangles of monomials in \(X_j,L_i\) and \(X_j,Z_i\), with \(X_j\)-degree through \(k^2\) and second degree through \(k\). If both fail independence, nonzero polynomials \(P(X,L),Q(X,Z)\) in the respective rectangles vanish at the selected tuples. Strip out factors depending only on \(X\), which discards at most \(2k^2\) selected points by distinctness. If either remaining polynomial is independent of \(X\), it has only boundedly many zeros on the remaining tuples, since \(s_i>0\) and both \(L_i,Z_i\) are strictly increasing in \(s_i\).

Otherwise the resultant in \(X\) is a nonzero polynomial in \(L,Z\) of bounded degree. Indeed the two polynomials cannot have a common nonconstant factor in \(\mathbb C[L,Z,X]\) involving \(X\), since such a factor would have to depend on \(X\) alone. The same holds over \(\mathbb C(L,Z)\) by the primitive-factor lemma. At each remaining point the resultant must vanish. A nonzero polynomial in \(s_i^2,e^{\tau_i s_i}+e^{-\tau_i s_i}\) has a uniformly bounded number of zeros for a given degree, by the linear-exponent version of the preceding Rolle argument. Thus both failures cannot occur on arbitrarily large such sets. This part requires no o-minimality.

## 4. Choosing centers by triangular interpolation

Regard each curved degree and the entire torus frequency, if present, as separate label coordinates. Among all nonempty sets of coordinates which admit slices of arbitrarily large cardinality in the row supports \(S_x\), choose an inclusion-minimal set \(I\). A slice fixes every complementary coordinate. Its row and fixed values may vary. Such a set exists if the cardinalities are unbounded, by taking the full coordinate set first. For **each** active coordinate \(i\in I\), after fixing also that coordinate the number of remaining tuples is bounded by a uniform constant \(C_0\) by minimality. This includes the case of a singleton \(I\).

Assume first that some curved coordinate \(i\) is active. A neighborhood of radius \(2k\) of any tuple in a selected slice contains at most \(C_0(4k+1)\) occupied tuples of the slice, by counting the possible degrees in that single curved coordinate. Use the maximum of the absolute degree changes and the sup norm on the torus. For each sufficiently large fixed \(k\) we can choose a slice on which the polynomial tests, before their common factor in (CTS3), have rank at least \(c k^3\).

* If the torus is absent or fixed, apply (CTS4) to the active curved coordinates.
* If the torus is active, arbitrarily large slices give arbitrarily many distinct \(q\)'s, since each occurs at most \(C_0\) times. The tuple \((X_j)_{1\le j\le p}\) is injective, so one component takes arbitrarily many values on these slices along a subsequence. Keep one tuple per such value and then retain one per distinct \(s_i\), losing a factor at most \(C_0\) in the latter step. The mixed rectangle assertion at the end of Section 3 applies. Rank on the larger slice is at least rank on this sublist.

View point evaluations as vectors in the dual of the chosen polynomial test space. Choose a first center with nonzero evaluation. Subsequently choose any occupied tuple whose evaluation is outside the span of the evaluations at **all** occupied slice tuples within distance \(2k\) of all previously chosen centers. Each prior center costs at most \(C_0(4k+1)\) dimensions. Thus this process selects at least \(c' k^2\) centers, any two at distance greater than \(2k\). At center number \(j\) one can choose a polynomial test which is one there and vanishes at every previously imposed slice tuple. There is no need to prescribe its values at future centers.

Multiply this test by the isolation polynomials of Section 2 for the fixed complementary coordinates and for the actual coordinates of the \(j\)-th center. More precisely use one per coordinate, with zeros at the other values within its \(2k\) range. All complementary coordinates are the same at all selected centers, so a tuple within \(2k\) of an earlier center but outside the slice is killed by at least one complementary factor. Earlier in-slice neighborhoods were already killed by the choice of test. In the current neighborhood only its central tuple survives. Its value remains nonzero, including the common factor of (CTS3). The total degree budget is still \(O(k)\) in the curved and time variables and \(O(k^2)\) in the torus exponents. Apply this test to the original row and denote the result by \(v_j\).

Apply words of length \(k\) in the original coordinate probes and the unit to each \(v_j\). Test their outputs on the radius-\(k\) neighborhoods of all centers. Each step changes every relevant coordinate by at most one. Thus in the earlier neighborhoods these outputs vanish. In the current neighborhood they are precisely the outputs from the one nonzero joint component of \(v_j\) at its center, and all of that component's outputs are confined there. By [CG](../dimensions_20261227/curvature_growth.md) their rank is at least \(\binom{k+d}{d}\), since the coordinate tuple has differential rank \(d\). Complexification on the torus does not change that proof. Taking these independent columns at each center gives a block triangular independence test, by examining the earliest center with a nonzero coefficient in any alleged relation. Therefore the total row-word rank is at least \(c' k^2\binom{k+d}{d}\) at total length \(O(k)\). This proves (CTS1) in this case.

## 5. A varying torus fiber with all curved degrees fixed

The remaining possibility is \(I=\{\text{torus}\}\). There are arbitrarily large torus supports in slices with all curved degrees \(\boldsymbol j\) fixed. The selected degree tuple can depend on the slice. We first convert the curved coefficients to elements of a common field, in a way that preserves independence under the highest-degree parts of later curved multiplications.

For each curved factor use the spherical lift of CS. The spaces \(H_j\) are restrictions of homogeneous harmonic polynomials of degree \(j\) in the sphere case and of invariant homogeneous harmonic polynomials of degree \(2j\) in the projective case. Map each such polynomial to its class modulo the Euclidean norm-square polynomial of the ambient real variables, using complex coefficients. This map on each harmonic degree is injective by the harmonic decomposition into a harmonic polynomial plus a norm-square multiple. It sends the top harmonic component of a product to the ordinary product of the polynomial classes. For a projective lift the harmonic decomposition commutes with the unit-scalar action and the same statement holds at top degree \(2(j+l)\).

For all curved factors together take the polynomial ring in the disjoint variable lists modulo their respective norm-square polynomials. This is an integral domain. Indeed each quadratic has rank at least three and is absolutely irreducible, since a product of two linear forms has rank at most two. Adjoining one list at a time, the quotient embeds in the corresponding quotient over the fraction field of the earlier domain by division in a variable in which the new quadratic is monic. The new quadratic still has rank at least three there. The vector-space tensor product of the individual harmonic maps is injective into the multi-graded quotient, by the separate variable lists. Let \(\mathbb K\) be its fraction field, or \(\mathbb C\) without any curved factor. These algebraic classes encode highest harmonics. They do not assign an angle or point to any microscopic vertex.

For every \(x,\boldsymbol j\), form the \(\mathbb K\)-valued sequence \(z_{x,\boldsymbol j}(q)\) of the corresponding joint harmonic classes of \(h_x\). Its support is exactly the occupied torus slice. The entire family over all \(x,\boldsymbol j\) obeys a bounded expansion under the torus heat alone. In fact the full heat row relation projected to \(\boldsymbol j\) has just the extra nonzero scalar heat multiplier of that fixed curved tuple. Dividing by this scalar expresses the torus heat of \(z_{x,\boldsymbol j}\) as a uniformly bounded **number** of rows \(z_{y,\boldsymbol j}\). No uniform scalar bound is needed.

Use [KM Sections 2–4](../dimensions_20261227/kernel_mixed.md) on these sequences. Its independence argument works over \(\mathbb K\): the scalar field has characteristic zero, the exponential constants remain distinct, and the operations in KF-A and KM are algebraic. In particular an ultraproduct of \(\mathbb K\)-valued sequences still has radical Laurent annihilators by coordinatewise multiplication, and all the finite Vandermonde and skew-division arguments apply. An infinite or unbounded support family has some \(X_i\) independent to arbitrary degree, so KM gives at least \(c k^{p+2}\) independent torus word outputs over \(\mathbb K\) on one such sequence at length at most \(C k\). For clarity the use here ends at KM's finite independence assertion, before estimating any physical ball by the rank. Only the family heat expansion above and the attested torus words are required. The row and degree tuple can vary with \(k\).

Return to the corresponding actual row. Place the curved isolation test of Section 2 with width \(2k\) **after** the chosen torus words. The torus words preserve every curved tuple and acquire only a nonzero scalar on the chosen tuple, depending on word length. The subsequent isolation multiplies all these outputs there by the same nonvanishing function of \(q\), preserving independence over \(\mathbb K\).

For each of the resulting \(c k^{p+2}\) columns apply exactly \(k\) more steps, with the curved coordinates and the unit only. For every multi-index \(\boldsymbol a\ge0\) with \(\sum_i a_i\le k\), take \(a_i\) coordinates on factor \(i\) in a fixed factor order, padding with the unit. Their products at top degree span the entire harmonic space \(H_{\boldsymbol a}\). For spheres this is immediate from the homogeneous monomials. For projective coordinates, a power of the zonal function \(t(x,y)^{a_i}\) is a product of \(a_i\) affine combinations of the coordinates, and its projection onto degree \(a_i\) is a nonzero multiple of the zonal kernel at that degree by orthogonal polynomial leading coefficients. Varying \(y\) spans the degree by the reproducing property. Take a basis of such top products by linear combinations of the allowed words.

Test at output curved tuple \(\boldsymbol j+\boldsymbol a\). No other original curved tuples outside the isolated neighborhood can contribute. In a putative dependence take a maximal total \(\sum_i a_i\) with any nonzero coefficient. Among all columns still present only those with this same multi-index can reach its test tuple, since no coordinate can raise a degree by more than one and attaining the full increase requires raising at every nonunit step. The intermediate degrees on that path depend only on the fixed order and tuple. Its heat factors therefore give a common nonzero scalar times the same torus multiplier \(K_{\rm torus}^k\) at every \(q\). Its top product is multiplication by the corresponding polynomial class in \(\mathbb K\). Removing the common factors, a relation would be a \(\mathbb K\)-linear dependence among the selected torus columns. Independence forces the coefficient class of each column to vanish, and the chosen top-product basis then forces every complex coefficient to vanish. This proves the asserted independence across all the curved words used here.

Finally \(\sum_{|\boldsymbol a|_1\le k}\dim H_{\boldsymbol a}\ge c' k^{d-p}\). For example, products of at most \(k\) of the curved coordinates lie in these degrees, and \(d-p\) algebraically independent coordinates give that many polynomial monomials up to constants. Without curved factors the count is one. The rank is at least \(c''k^{d+2}\) in all cases, proving (CTS1). \(\square\)
