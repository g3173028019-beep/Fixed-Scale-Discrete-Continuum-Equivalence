# A single generic binary sensor at all positive times on flat tori

The main improvement over [CE §§5–7](check-exponential.md)
is simultaneous uniformity in the sampling time for **one
real sensor** in higher dimension. No separate harmonic readings
are required.

## 1. Statement, topology and quantifiers

Let \(K_t e_x=\exp(-tQ(x))e_x\) on the flat \(d\)-torus, using
integer character indices \(x\in\mathbb Z^d\). Take any
positive definite real quadratic form \(Q\), with polarization
\(B\). No orthogonality of the integral directions, rationality
or Diophantine hypothesis is needed.
Write \(\lambda_N(t,p)\) for the cyclic Hilbert–Schmidt norm
of the space of nonempty words of length at most \(N\) in
\(K_t\) and \(K_t^{1/2}M_p K_t^{1/2}\), as in CE5.

**Theorem G.** For any prescribed
\(g:\mathbb N\to[1,\infty)\) with \(\log g(N)=o(N)\),
a residual set of single real sensors satisfies
\[
          \limsup_{N\to\infty}\
              \inf_{t\in I}\frac{\lambda_N(t,p)}{g(N)}
                  =\infty
                   \quad\text{for every nonempty compact }
                          I\subset(0,\infty).
                   \tag{G1}
\]
Moreover the infimum may run simultaneously over all
\((Q,t)\) in **any compact family of positive forms and positive
times**, for the same residual sensors. These sensors can
simultaneously be required to be cyclic at every such metric and
positive time. Section 9 verifies this strengthened quantifier.
The theorem applies separately in the
following Baire spaces, and on the open subsets where \(0<p<1\):

* \(C^r(\mathbb T^d,\mathbb R)\) for \(0\le r<\infty\), and
  \(C^\infty\) with its usual Fréchet topology.
* For each fixed finite strip width \(R>0\), real-on-the-torus
  periodic holomorphic functions on \(|\operatorname{Im}\theta_i|<R\)
  with the topology of uniform convergence on compact substrips.
  One can also take those continuous to the closed strip with
  the uniform norm there.
* Entire periodic functions real on the real torus, with the
  topology of uniform convergence on compact substrips.

For every such sensor and every one positive time, stationary
directed realizations under (AC2) obey
\(\limsup_N V(N)/g(N)=\infty\). A single superpolynomial
subexponential envelope therefore excludes all finite placement
dimensions simultaneously for all positive times. For example,
one may take \(g(N)=\exp(\sqrt N)\). This statement does not
assert uniformity of the onset or a positive exponential rate
for each generic sensor. One can intersect countably many
specified envelopes, without interchanging the residual
quantifier with all possible envelopes.

### 1.1. Check of the original quantifiers

In CE5 the nested-span comparison is valid for the cyclic norm.
On positive Hilbert–Schmidt inputs, adding orthonormal summands
increases the output in positive order and hence its
Hilbert–Schmidt norm by trace pairing. The supremum over
positive inputs suffices by the singular-expansion
Cauchy–Schwarz estimate there. A finite independent family of
word combinations remains independent locally and can be
orthonormalized continuously in Hilbert–Schmidt norm. Thus
\(\lambda_N\) is jointly lower semicontinuous. For fixed \(N\)
the infimum on a compact time interval retains lower
semicontinuity, by passing to convergent subsequences of
minimizing times. Lower semicontinuity does not give upper
stability when a word span gains dimension.

CE6 as written proves the different order
\(\forall t\ \limsup_N\lambda_N(t,p)/g(N)=\infty\).
The finite open cover in its last step may use different
lengths at different times. Replacing the lengths by the
largest one without controlling the larger denominator \(g(N)\)
would not justify (G1). Its actual assertion is valid. In
particular the divided filter there really does have zero
constant term at all nearby heat times, rather than just at
the center of the chosen neighborhood. This matters for the
joint continuity in its last step. The binary proof in CE6
chooses a pole parameter above every heat multiplier on the
chosen compact interval. This need not approximate in a
prescribed wide analytic strip. Section 4 below uses finitely
many arbitrarily small pole parameters instead. The analytic
statements use explicit topologies; no category conclusion
on an unspecified union of strip spaces is intended.

## 2. A finite background: separating the heat diagonals

For now \(Q\) may be **any** real positive definite quadratic
form, and \(B\) its polarization. Fix \(t>0\), write
\(q=e^{-t}\), \(K=K_t\), and define
\[
               U(x)^s=q^{2B(x,s)},\qquad H(x)=q^{Q(x)} .
\]
Thus \(U(x)\) is a \(d\)-tuple of positive numbers. The
Laurent ring in these variables is denoted by \(\mathcal R\).
The values \(U(x)\) are Zariski dense in the complex torus:
distinct exponents give distinct characters on \(\mathbb Z^d\)
by positive definiteness, hence linearly independent functions.
Let \(\rho_s U(x)=U(x+s)\).

Choose a symmetric finite set \(S\subset\mathbb Z^d\setminus\{0\}\)
containing \(\pm e_i,\pm2e_1\) and the support of a desired
trigonometric approximation after removal of its mean. Enlarge
it so that its **linear** symmetries are just \(\pm I\),
independently of the metric. In dimension at least two adjoin
one opposite pair \(\pm R(e_1+\cdots+e_d)\) with \(R\) greater
than every old coordinate modulus. On each coordinate axis
then add enough opposite pairs so the counts on those axes
are pairwise different and larger than the count on any other
line through zero. A linear symmetry preserves every coordinate
axis and therefore acts by signs, since it permutes finite
nonzero sets there. The new multicoordinate pair forces
agreement of the signs. In dimension one this is automatic.
Write
\[
           p_0=\sum_{s\in S} c_s e_s,\qquad
            c_{-s}=\bar c_s\ne0,\qquad
            c_{e_1}^2\bar c_{2e_1}\notin\mathbb R .
\]
These conditions cost arbitrarily small changes in the finite
approximation. A constant background may be restored using the
available blank. Use only \(K\) and \(X_0=K^{1/2}M_{p_0}K^{1/2}\).

**Lemma G2.** In their complex word span one has, for each
Laurent polynomial \(P\) and each fixed shift \(s\),
\[
                 K^H P(U),\qquad
                 K^{H+1/2}M_{e_s}K^{H+1/2}
                 \tag{G2}
\]
for all sufficiently large integers \(H\). For any fixed
finite list of desired monomials and shifts, both the necessary
padding and the word lengths at the first such common padding
can be bounded uniformly in \(t>0\). Coefficients can depend
on time and need not remain bounded.

### 2.1. First obtain a nonzero ideal

Take a loop of increments \(s_1,\ldots,s_l\in S\), with
partial sums \(v_0=0,v_1,\ldots,v_l=0\). Its chronological
path in a word with these sensor occurrences has heat slots
\(H_j=H(x+v_j)\). Laurent polynomials in the ratios
\(H_j/H_{j-1}\) are legitimate after multiplying by a common
monomial of heat slots. The exponents at the two ends must
be at least \(1/2\) and half-integral, and the internal
exponents at least one and integral. Increase the common
padding to meet all these bounds. Since the ratios have
total degree zero, the resulting terms all have one total
degree. The actual operator still sums over all competing
paths.

Choose a loop visiting all \(\pm e_i\) and all \(e_i+e_j\)
for \(i\ne j\), and using every increment in \(S\), by
concatenating excursions and their retracings. Its scalar
coefficient is a positive real number. A second loop obtained
by adding \(e_1,e_1,-2e_1\) has a coefficient with nonzero
imaginary part. The following separation works for each loop.

The vector of log ratios in base \(q\) is
\[
         \big(2B(x,s_j)+Q(v_j)-Q(v_{j-1})\big)_{j=1}^l .
         \tag{G3}
\]
As \(x\) ranges over \(\mathbb R^d\) the direction space of
this affine image is the column space of the matrix with rows
\(s_j^\top\), a rational space. A competing path has dimension
at most \(d\). If its affine image contains the target image
they must agree. Equality of directions gives an invertible
real map \(A\) carrying every \(s_j\) to the corresponding
competing increment. This permutes \(S\) by the choice of
loop. Equality of offsets modulo the common direction space,
after summing successive components, implies
\[
                       Q(Av_j)-Q(v_j)=b(v_j)
\]
for a linear functional \(b\). At the two signs of each
coordinate axis this gives \(b=0\). The visits to the pair
sums then imply that \(A\) preserves \(Q\), so \(A=\pm I\).

Every other path can be killed by a Laurent binomial. Choose
an integral normal to its direction space whose value on its
affine image is constant and not identically that same value
on the target. Such a normal exists by rationality of the
directions. Subtract the corresponding power of \(q\) from
the normal monomial of the ratios. Multiply over all unwanted
paths and clear with the prescribed heat powers. The target
contribution is \(c K^H P(U)\) with \(P\ne0\) Laurent; the
negative loop contributes \(\bar c K^H P(U^{-1})\).
The inverse contribution cannot be removed by changing
waits alone, but its pairing with the target can be weighted
by \(F(U),F(U^{-1})\) for any Laurent \(F\). Use the slots
at the signed coordinate visits to insert powers of
\(H_j/H_0\) and divide by the corresponding constants. Extra
padding for these particular ratios is needed only at the
initial zero slot, so it contributes a common power of \(K\).

Bring the two loop polynomials to the common product by
weighting each with the other one. Match their heat powers
by exterior blanks. The two vectors \((c,\bar c)\) are
independent, so the positive orientation can be isolated.
It follows that the ideal
\[
      \mathcal I=\{P\in\mathcal R:\ \text{for every }F\in\mathcal R,
                \ K^H P(U)F(U)\text{ is available for some }H\}
\]
contains a fixed nonzero polynomial \(P_0\). Different
padding exponents can always be matched by adding blanks.

### 2.2. Removing the exceptional zero set

Fix \(s\in S\). From a middle site \(y\), the incoming edge
with increment \(s\) has ratio of starting to middle heat
entries
\[
                       L_s(y)=q^{Q(s)} U(y)^{-s}.
\]
For \(P\in\mathcal I\) consider \(X_0 K^H P(U) X_0\), with
the rightmost factor used first. At the middle address
insert the interpolation polynomial
\[
            \prod_{\tau\in S,\ \tau\ne s}
                      \big(H_{\rm start}/H_{\rm mid}
                                      -L_\tau(y)\big)
\]
and the identical one with the final heat in place of the
starting heat. Implement each middle multiplier by the ideal,
choose the common middle power sufficiently large, and put
the remaining nonnegative powers at the endpoints. The surviving path has
\(y=x+s\) and returns to \(x\), because \(S=-S\). Its
comparison and middle polynomial factors are
\[
             P(\rho_s U)
                \prod_{\tau\in S,\ \tau\ne s}
                    (L_s(\rho_s U)-L_\tau(\rho_s U))^2
                          \, .
                          \tag{G4}
\]
The extra factor in the actual list is a nonzero constant
times \(K^{H+2}\) times a Laurent monomial \(U^{(H+1)s}\).
The middle degree may depend on the extra multiplier.
Sections 2.3–2.5 address this dependence explicitly.

### 2.3. The path formula with its actual padding

Call a Laurent polynomial available up to heat if \(K^H\)
times it belongs to the word span for some integer \(H\).
Write \(\mathcal B\) for this linear space; it contains
\(\mathcal I\). For a path \(s_1,\ldots,s_k\) in \(S\) put
\(v_j=\sum_{l\le j}s_l\), \(a=v_k\), and
\[
        C(U)=\prod_{j=1}^k\ \prod_{\tau\ne s_j}
              \big(L_{s_j}(\rho_{v_j}U)
                      -L_\tau(\rho_{v_j}U)\big).
\]
For every \(P\in\mathcal I\) and \(F\in\mathcal R\) there
exists an integer \(H\ge0\) such that
\[
              U^{Ha} C(U)^2 P(\rho_a U)F(U)\in\mathcal B .
              \tag{G5}
\]
The same holds at every larger \(H\). This formula deliberately
retains the unknown monomial.

To prove it, take \(k\) sensor occurrences on each side of
the middle diagonal. For the path into the middle, use at each
slot the product of the ratio factors in Section 2.2, now with
the comparison monomial evaluated at
\(\rho_{v_j-a}U(y)\), where \(y\) denotes the middle address.
Reading the tests backwards from \(y\) forces the last incoming
increment to be \(s_k\), then the preceding one to be
\(s_{k-1}\), and so on. A different increment gives a zero
factor, including at collisions. Use the same tests in reverse
on the other side to force the path to retrace its course.
All comparison monomials are known Laurent polynomials at
the middle. Clear the nonmiddle denominators by a fixed common
heat padding of all the slots there. Clear the middle ones
and implement all the Laurent multipliers times \(P\) by
taking the middle power sufficiently large. The unfiltered
heat factors on the surviving path then give a scalar times
a common power of \(K\) times \(U^{w+Ha}\), with fixed integral
\(w\) from the nonmiddle slots. The half powers are at the
two endpoints with displacement zero. The constant is nonzero
since the return uses the opposite increments. Supply
\(U^{-w}F(U)\) by evaluating it at \(\rho_{-a}U(y)\)
in the middle. The chosen middle degree may depend on this
choice, which is precisely (G5).

### 2.4. Escape in the lattice of constant characters

Suppose \(\mathcal I\) is proper and take an irreducible
component \(Z\) of maximal dimension of its zero set in the
complex torus. Write
\[
         L_Z=\{v\in\mathbb Z^d: U^v\text{ is constant on }Z\}.
\]
This lattice is nonzero. Indeed \(Z\) is contained in the zero
set of \(P_0\), a product of monomials and binomials from
Section 2.1. Thus one nontrivial binomial vanishes on it.
Put \(x_Z\in\operatorname{span}_{\mathbb R}L_Z\) equal to the
unique vector representing
\[
                  \log_q|U^v|=2B(x_Z,v),\qquad v\in L_Z .
\]
Choose \(Z\) among all maximal-dimensional components with
\(Q(x_Z)\) largest. Translation \(\rho_w\) preserves \(L_Z\)
and adds to \(x_Z\) the orthogonal projection of \(w\) onto
its real span for the form \(B\).

We claim that there is a path with
\[
                a\in L_Z,\quad Q(x_Z+a)>Q(x_Z),
                      \qquad C|_Z\not\equiv0 .
                      \tag{G6}
\]
Put \(x=x_Z\) and group the increments in \(S\) by their
classes modulo \(L_Z\). At a displacement \(w\) from the
starting point an increment \(s\) is admissible, meaning
all its comparison factors are nonzero as functions on
\(Z\), if \(B(x+w,s)\) is maximal in its class. Indeed for
\(\tau\) in a different class the ratio is nonconstant, and
in the same class equality of the two \(L\)-values would
require
\[
            2B(x+w,s-\tau)+Q(s-\tau)=0 ,
\]
impossible for a maximizing \(s\ne\tau\).

If every class is a singleton take a nonzero \(a\in L_Z\)
with \(B(x,a)\ge0\) and use any path to it, possible by
the signed coordinate generators. Otherwise in a nonsingleton
class \(C_0\) choose distinct \(s,t\) maximizing and minimizing
\(B(x,\cdot)\), respectively. As first step use either \(s\)
or \(-t\), both admissible. As second step maximize in the
opposite class at the new position. At least one of these
choices gives a nonzero total increment. Indeed, if the
immediate reversal were maximizing in both cases we would have
\[
          B(x+s,s-t)\le0,\qquad B(x-t,s-t)\le0 .
\]
The first follows by comparing \(-s\) with \(-t\), the second
by comparing \(t\) with \(s\). Adding gives
\(2B(x,s-t)+Q(s-t)\le0\), since
\(B(s,s-t)-B(t,s-t)=Q(s-t)\), a contradiction.
The nonzero total lies in \(L_Z\) and its pairing with \(x\)
is nonnegative by the first extremal choice. The product of
the nonzero comparison factors is nonzero by irreducibility.
This proves (G6).

### 2.5. Closing the ideal

By maximality of \(Q(x_Z)\) the translate \(\rho_a Z\)
is not contained in the zero set of \(\mathcal I\). If it
were, it would itself be a maximal-dimensional component,
since dimensions are preserved by translation. Choose
\(P\in\mathcal I\) with \(P(\rho_a U)\) nonzero on a dense
open subset of \(Z\). Thus \(D=C^2P(\rho_a U)\notin\mathfrak p\),
where \(\mathfrak p\) is the prime ideal of \(Z\).

There exists \(W\notin\mathcal I\) with
\((\mathcal I:W)=\mathfrak p\). Indeed in the quotient by
\(\mathcal I\), localization at the minimal prime corresponding
to \(\mathfrak p\) leaves a Noetherian local ring whose only
prime is the maximal ideal. This ideal is nilpotent, being
finitely generated by nilpotents. Choose a nonzero element
killed by it and clear the denominators. Multiplying by one
further element outside \(\mathfrak p\) kills all the finitely
many generators of \(\mathfrak p\) before localization, while
the chosen element remains nonzero after localization. This
gives the asserted \(W\).

Apply (G5) with \(W F\) instead of \(F\), for arbitrary
\(F\in\mathcal R\). Since \(U^a\) equals a nonzero constant
\(c\) on \(Z\), \(W(U^{Ha}-c^H)\in\mathcal I\) for **every**
\(H\). Subtract the corresponding element of \(\mathcal I\)
from (G5) and divide by \(c^H\). This gives \(WDF\in\mathcal B\)
for every \(F\), so \(WD\in\mathcal I\), contradicting the
annihilator property and \(D\notin\mathfrak p\). We have
proved \(\mathcal I=\mathcal R\), which proves the diagonal
part of (G2) without any unaccounted heat powers.

For the shift part use the two endpoint diagonal families
to multiply \(X_0\) by arbitrary Laurent polynomials in
\(U(i)/U(j)\), with sufficiently large equal heat powers
at both ends. These ratios separate its finitely many
increments by positive definiteness of \(Q\). Ordinary
finite interpolation isolates each signed generator. Products
give any fixed shift. The extra internal heat factors are
a nonzero constant times a power of \(K\) and an integral
Laurent monomial at the input, both absorbed by exterior
diagonal factors and a common sufficiently large padding.

## 3. Why the length can be bounded uniformly in time

We give a compactness argument which avoids any estimate on
path-filter coefficients or on a degree in algebraic
elimination. All constructions of Lemma G2 work over the
following field as well. Given any sequence \(t_n>0\) take a
nonprincipal ultrafilter on the positive integers and use the
field of complex sequences modulo equality on an ultrafilter
set. A nonzero class is inverted on such a set. The field
is algebraically closed, since a fixed nonconstant polynomial
has its given degree and admits a chosen root coordinatewise
on an ultrafilter set. Its real subfield of real sequences is
ordered by the same rule. Fixed real scalars embed as constant
sequences. Use the classes of \(q_n^a=\exp(-t_n a)\) for all
fixed real exponents \(a\), and on nonzero scalars use the
additive homomorphism
\[
            [z_n]\longmapsto[\log_{q_n}|z_n|]
\]
into the ordered real field. This has exactly the values
required on the fixed heat factors. Positive definiteness of
\(B\) on this field follows by its fixed real Cholesky
factorization.

Use formal path coefficients, with \(K\) and \(U\) at the
starting address regarded as indeterminates and their
translates given by the fixed multiplicative heat identities.
The proof of Section 2 gives the Laurent identities over
this field as well. In Section 2.1 the competing normals are
fixed integral vectors; distinct real log constants give
distinct powers for all \(t_n\). In Section 2.4 the vector
\(x_Z\) is obtained by solving finitely many linear equations
in the ordered real field. One may choose a largest of the
finitely many squared norms there. The comparison uses only
addition, inequalities and positive definiteness. All other
steps are over the algebraically closed coefficient field,
including the maximal ideal theorem for the Laurent ring.

Suppose now the finite common length and padding bound failed.
Take \(t_n\) for which no bound at most \(n\) suffices for
the fixed list of desired operators. The proof in this field
ends with finite word combinations at some standard integer
length and padding. Each such identity involves finitely many
Laurent coefficient equalities on finitely many diagonals.
Choose representatives for their scalar coefficients and
intersect the finitely many ultrafilter sets where those
equalities hold. This gives actual identities on an unbounded
set of indices, a contradiction. It proves the uniform length
claim in (G2). We use this same argument in Section 5 below
for operators with finitely described geometric tails. No
norm estimate or limiting hidden operator is being taken
over the ultrafilter.

## 4. A perturbation invisible at the background

Write \(v=e_1\), and let \(\Lambda=B(v,\mathbb Z^d)\) have
an integral basis \(\beta_1,\ldots,\beta_r\) as an additive
subgroup of the reals. Thus \(1\le r\le d\). In a rectangular
metric \(r=1\). Take \(2r+1\) arbitrarily large positive
numbers \(s_\nu\) rationally independent over \(\mathbb Q\),
put \(a_\nu=e^{-s_\nu}\), and perturb the given real finite
background by \(\delta p_1\), where
\[
   p_1(\theta)=\sum_{\nu=1}^{2r+1}\sum_{k\ne0}a_\nu^{|k|}e^{ik\theta_1}.
   \tag{G8}
\]
At any \(t>0\), at least one
\(a_\nu\) has ratio to **each other member** of the list
\(\{a_j,a_j^{-1}:1\le j\le2r+1\}\) outside
\(q^{2\Lambda}\). Indeed the rational span of the \(s_i\)
intersected with \(\operatorname{span}_{\mathbb Q}(t\Lambda)\)
has dimension at most \(r\).
Each possible collision uses one or two coordinates of this
rational basis \(s_i\). A basis chosen among the collision
differences uses at most \(2r\) indices, so at least one
coordinate is absent from every collision. This avoids a
lower bound on the sizes of the \(a_\nu\).

Use \(d+1\) sensor occurrences. For each background path
\(\tau\in S^{d+1}\) choose a nonzero integral normal
\(n^\tau\) to the direction space of (G3), possible by
dimension. Let \(b^\tau\) be its scalar product with the
constant offset vector there. Use the complete filter
\[
      \Psi=\prod_{\tau\in S^{d+1}}\left(
          \prod_{j=1}^{d+1}(H_j/H_{j-1})^{n_j^\tau}
                         -q^{b^\tau}\right).
             \tag{G9}
\]
Multiply by \(\prod H_j^{B_j}\), with sufficiently large
half-integral endpoint exponents and integral internal
exponents. This is a word combination which vanishes on the
finite background for **every** heat time. Evaluate it on
\(p_0+\delta p_1\), divide by \(\delta\), and take the
Hilbert–Schmidt limit \(Y_0\) at zero. It has exactly one
perturbing increment and \(d\) background increments. The
extension to \(\delta=0\) is jointly continuous in \(t>0\)
and \(\delta\), since the constant term of the polynomial
expansion vanishes identically. The heat exponents in the
filter and clearing can be chosen once for all times.

### 4.1. Selecting one path before extracting a tail

A path contributing at first order specifies the position of
the unique perturbation and its \(d\) other increments in
\(S\). Call this finite data its shape. Given input \(x\)
and output \(y\), each intermediate address is either a fixed
offset of \(x\) before the perturbation or a fixed offset
of \(y\) afterwards. Accordingly its heat ratio to the
initial heat is one of
\[
          q^{Q(s)}U(x)^s,\qquad
          \frac{H(y)}{H(x)}q^{Q(s)}U(y)^s
          \tag{G10}
\]
for a fixed integer vector \(s\).

Select the shape with first \(d\) increments \(e_1,\ldots,e_d\)
and the perturbation last. Write \(b=e_1+\cdots+e_d\).
Its output is \(y=x+b+kv\) for \(k\ne0\). For every other
shape choose one internal slot \(j\) whose expression in
(G10) is different: take a slot after its earlier perturbation,
or a slot with different partial sums if its perturbation is
also last. Multiply the first-order expansion by the product
of the differences
\[
             H_j/H_0 - \text{the competing monomial in (G10)}.
\]
This operation is legitimate in the limit. Indeed first expand
the extra product. For each resulting choice of **internal**
heat powers in (G9), the zeroth-order list is still identically
zero at every time because the original annihilator is retained.
Divide each such list by \(\delta\). Apply the required
**endpoint** Laurent factors by the background operators of
(G2) in the limit, using common large exterior heat powers
to absorb every negative exponent. Ratios of endpoint heat
entries merely change their relative padding. Thus the
multipliers from the background do not contribute additional
first derivatives. Each divided list still extends jointly
continuously to \(\delta=0\).

Now only the selected shape survives. Every extra comparison
factor is nonzero on that shape as a Laurent expression.
Different unperturbed partial sums give different characters
of \(U(x)\). A slot after a competing perturbation has the
factor \(H(y)/H(x)\), which has a nonzero quadratic power
in the unbounded integer \(k\). The same argument applies
to (G9): a nonzero last component of its normal produces a
nonzero such quadratic power, and otherwise the independent
\(d\) initial increments give a nonconstant character of
\(U(x)\). Multiplying on the left by the padded shift
\(-b\) now leaves only output \(x+kv\). Its additional heat
factors absorb into the endpoint powers and a nonzero
Laurent monomial.

### 4.2. The coefficient ring on the selected family

For input \(x\) and output \(y=x+kv\) put
\[
    V=U(x),\qquad \Xi_j=q^{2k\beta_j},\qquad
    \Omega^s=q^{2kB(v,s)}=U(y)^s/V^s,\qquad
    Z=H(y)/H(x).
\]
Each \(\Omega^s\) is a Laurent monomial in \(\Xi\), and
each \(\Xi_j\) is one of the \(\Omega^s\). The ring
\(\mathcal D=\mathbb C[V^{\pm1},\Xi^{\pm1},Z^{\pm1}]\)
is a Laurent ring in independent variables in the following
sense. No nonzero polynomial vanishes identically on these
values for all \(x\) and all sufficiently large \(k\).
Indeed \(Z=q^{k^2Q(v)}V^{kv}\), so distinct \(Z\)-powers
give disjoint exponent supports in \(V\) for all large \(k\).
The \(V\)-values are Zariski dense and the exponential
bases for different \(\Xi\)-monomials are distinct positive
reals. The same holds for the negative tail.

After stripping two endpoint powers of heat, each a half
integer at least \(1/2\) with sum the total elapsed length,
the selected operator has entries of the form
\[
     \sum_\nu a_\nu^k P_{\nu,+}(V,\Xi,Z)\quad(k>0),\qquad
     \sum_\nu a_\nu^{-k}P_{\nu,-}(V,\Xi,Z)\quad(k<0).
\]
Here the coefficients are in \(\mathcal D\), and each positive
component is nonzero by Section 4.1. To check the shell
bookkeeping, count the initial and final half powers separately.
Replace every internal heat by the heat of the nearer
unperturbed endpoint times its offset monomial (G10).
After the output correction shift the additional middle
powers are integral. Ratios of the two endpoint heats are
exactly \(Z\). At the missing diagonal \(k=0\) the coefficients
are zero.

## 5. Extracting a single infinite tail

Use the algebra of limits generated by the background words
and the finitely many divided lists of Section 4. Each list
counts at its original word cost. Every fixed computation
has a jointly continuous Hilbert–Schmidt extension at the
chosen time and \(\delta=0\) as above. Call a tuple of
\(2(2r+1)\) Laurent polynomials obtainable if it gives
the two tails as in Section 4.2 with some endpoint padding,
on the indicated family \(y=x+kv\) only. Allow a finite
exceptional strip in \(k\) on which each stripped diagonal
is a Laurent polynomial in \(V\).

The obtainable tuples form a \(\mathcal D\)-module. The
variables \(V,\Xi\) and inverses are implemented at the
endpoints by (G2); for \(Z^p\) change the relative endpoint
powers by \(p,-p\), adding common large exterior powers.
Make both final powers equal term by term before summing.
One may translate the output by \(v\) or translate the two
addresses simultaneously by any \(w\in\mathbb Z^d\).
Compose with fixed shifts of (G2). At the added junction each
old half-integral endpoint power combines with a new one to
give an integral power. Replacing it by the heat at the
new endpoint therefore introduces only an invertible
Laurent monomial and nonzero scalar, removable by the module
rule. The exceptional strip may grow by finitely many
diagonals under these operations.

Writing \(c=a_\nu\) or \(a_\nu^{-1}\) for the corresponding
tail base, the output translation on the tuple sends
\(P_c\mapsto c\,\sigma P_c\) where
\[
     \sigma:\ V\mapsto V,\quad
       \Xi_j\mapsto q^{2\beta_j}\Xi_j,\quad
       Z\mapsto q^{Q(v)} V^v\Omega^v Z .
       \tag{G11}
\]
Simultaneous translation by \(w\) sends
\(V^s\mapsto q^{2B(w,s)}V^s\), fixes \(\Xi\), and sends
\(Z\mapsto \Omega^w Z\).

Choose the isolated positive base \(a\) of Section 4. To
kill another nonzero component \(P_c\), subtract
\(c(\sigma P_c)\) times the original tuple from \(P_c\)
times its output translate. If this killed the desired
component as well, \(h=P_a/P_c\) would satisfy
\(\sigma h=(c/a)h\). Expand in \(Z\) at zero. If the
leading exponent is \(l\), the order in \(V_1\) of its
coefficient would change by \(l\) under this equation, so
\(l=0\) since \(v=e_1\). For the resulting nonzero rational
coefficient in \(V,\Xi\), compare the lowest successive
Laurent exponents in the \(\Xi_j\)'s. They force
\(c/a\in q^{2\Lambda}\), a contradiction. After finitely
many steps only the chosen component remains.

The ideal of obtainable polynomials on that component is
nonzero and stable under the translations. Pick \(P\)
with fewest distinct \(Z\)-powers, and write \(P_l\)
for one nonzero coefficient. The combination
\[
       P_l\,\sigma P -
           (q^{Q(v)} V^v\Omega^v)^l(\sigma P_l) P
\]
has fewer such powers and must be zero. A second exponent
would contradict the same order comparison in \(V_1\) on
the ratio of two coefficients. Remove the single \(Z\)-power
as a unit. Ordinary Vandermonde elimination by \(\sigma\)
separates the remaining powers of \(\Xi\), and simultaneous
translations separate all powers of \(V\), by positive
definiteness. This yields a Laurent unit and hence one.

Correct the finite exceptional strip by the fixed shifts of
(G2) and its diagonal factors, since \(Z,\Xi\) on a fixed
diagonal are constant multiples of Laurent monomials in
\(V\). Match both endpoint paddings at \(H+1/2\). We have
obtained the following three limit letters:
\[
       K^{H+1/2}M_{\sum_{k\ge1} a^k e_{kv}}K^{H+1/2},
                  \qquad\text{its adjoint},\qquad K^{2H+1}.
                  \tag{G12}
\]

Both \(H\) and the lengths of these three fine-step lists
have a finite common bound uniform for \(t>0\). Repeat the
sequence-field argument in Section 3. Among the finitely
many bases choose one isolated on an ultrafilter set.
Then none of the forbidden equalities with any fixed
integral exponent vector holds in the field. All Laurent
elimination steps and corrections are finite algebraic
operations there. The proof is about formal coefficient
tuples. Equality of those finitely many Laurent coefficients
and of the finite diagonal corrections transfers back to
coordinatewise identities on an ultrafilter set. This
contradicts any sequence of unbounded minimum lengths.
Increase \(H\) to its common upper bound by adding exterior
blanks and retain one length bound \(C\).

## 6. A common witness length and passage to generic sensors

Fix a compact time interval \(I\subset(0,\infty)\). The
three limiting letters of (G12) constitute the one-coordinate
geometric experiment at coarse step \(2H+1\), on the whole
torus. The oblique rectangle estimate in Section 7, at
common length \(1+b+m\) with \(b\) chosen uniformly on the
interval and over the finite list of possible \(a\)'s, gives
\[
           \lambda(\text{limit span of length }N)
                    \ge c_I\,2^{m/2}/(m+1)^d,\qquad
                N=C(1+b+m).
                \tag{G13}
\]
The constant is independent of time. The Hilbert–Schmidt
basis for the span may have no uniform conditioning. This
does not enter the estimate. Here a limit span means the
finite-dimensional span of the evaluated limit words at
that length, with the padding and coefficients allowed at
the given time.

Given \(B,N_0\), choose **one** \(m\) with \(N\ge N_0\)
and the lower bound (G13) greater than \(2B g(N)\), possible
by subexponential growth. At every \(t_0\in I\) choose finite
lists witnessing the strict bound there. When \(t\) varies
near \(t_0\) keep all background coefficients and further
algebra choices at \(t_0\), but retain the displayed
time-dependent (G9) in every divided generator. Their
jointly continuous extension to \(\delta=0\) was checked in
Section 4. An independent Hilbert–Schmidt basis of the
chosen finite span persists and varies continuously after
orthonormalization. By norm monotonicity the actual length
\(N\) word space satisfies \(\lambda_N(t,p_0+\delta p_1)>
B g(N)\) near \(t_0\) for all sufficiently small nonzero
\(\delta\). Finitely many neighborhoods cover \(I\). Because
the same \(N\) serves all of them, the resulting lower bound
is uniform on \(I\). This is the uniform-in-time improvement
over the quantifiers of CE6.

The finite backgrounds of Section 2 are dense in each of
the announced topologies. On compact substrips use Fourier
approximation from a larger substrip; at the boundary of
a fixed closed strip use product Fejér averages of real
translations and uniform continuity. These preserve the
reality condition. For finite \(C^r\) and \(C^\infty\) use
the same averages on the finitely many relevant derivatives.
Restore the original mean and make the finite nonvanishing
and phase adjustments as small as necessary. For strip spaces
take all \(s_\nu\) in (G8) larger than the strip width.
For the space of entire functions choose them larger than
the finitely many widths defining the given neighborhood.
The perturbed sensor in the latter case need not be entire.
Once a strict uniform finite-length witness is established,
approximate that particular sensor on the controlled strip
by a finite trigonometric polynomial, which is entire and
preserves the strict bound by lower semicontinuity. All
choices can preserve \(0<p<1\) on the compact real torus.

Consequently for each \(j,B,N_0\) the open set of sensors
with \(\inf_{1/j\le t\le j}\lambda_N(t,p)>B g(N)\) for
some \(N\ge N_0\) is dense. Intersect over these integers.
Finally impose cyclicity at \(t=1\) by approximating a countable
dense list of vectors by word columns to rational precisions.
These open conditions are dense by the shifts in (G2).
The closed cyclic span for any \(t>0\) reduces \(K_t\) and
the sensor multiplier, the latter by commutation with the
injective half-heat and its dense range. The spectral
projections of \(K_t\) do not depend on \(t>0\). Hence the
cyclic space is identical at every such time. This proves G1
and the claimed single-clock consequence via the cyclic cut.

## 7. Oblique heat on parallel Fourier lines

This section proves the estimate used in (G13). Write
\[
       Q(j,u)=b_1(j+\theta(u))^2+Q'(u),\qquad
       b_1=Q(v)>0,\quad
       \theta(u)=B(v,(0,u))/b_1 .
       \tag{G14}
\]
Here \(Q'\) is positive definite on \(\mathbb R^{d-1}\) by
completion of the square. The real linear shift \(\theta\) need
not take rational values. Let \(\tau=(2H+1)t\) and \(T=b_1\tau\).
The three letters in (G12) preserve every line \(u\) and
restrict to the geometric experiment with diagonal heat
\[
                        D_j(u)=e^{-\tau Q(j,u)} .
\]
The complementary Gaussian damping is useful only after
controlling all possible cancellations between short words.

### 7.1. A uniform bound on how many lines carry the norm

For every linear combination \(M\) of words of **exactly**
\(L\) coarse letters, the following concentration holds:
\[
        \sum_{\|u\|_\infty>C L}\|M|_u\|_{\rm HS}^2
                    \le \tfrac18 \|M\|_{\rm HS}^2
                    \tag{G15}
\]
for all sufficiently large \(L\), uniformly when \(\tau\)
ranges in a compact positive interval. Indeed fix a displacement
\(k=i-j\) on a line. For a path of \(L\) letters the sum
of the powers on its Gaussian slots is \(L\), with a half
power on either end and unit powers between them. Completing
the square shows that its contribution, after removal of
\(e^{-\tau L Q'(u)}\), is a scalar independent of \(j,u\)
times
\[
                   e^{-TL(j+\theta(u)+(a+k/2)/L)^2}
                         \qquad(a\in\mathbb Z),
                         \tag{G16}
\]
since the internal displacements are integers. The scalar
includes a residual Gaussian of modulus at most one by
the weighted variance identity, times the product of the
Fourier coefficients. These products are absolutely summable
over the displacements because the geometric series is.
Thus for the fixed diagonal there is a common function
\[
       f(x)=\sum_{a\in\mathbb Z} c_a
                 e^{-TL(x+(a+k/2)/L)^2},\qquad
                         \sum_a |c_a|<\infty .
\]
The bound on this sum need not be uniform over \(M\).

For \(0\le\omega<2\pi\) take the periodization
\[
                 F(z)=\sum_{j\in\mathbb Z}f(j+z)
                                      e^{-i\omega(j+z)} .
\]
It is entire by normal convergence, using the uniform bound
on the periodized real Gaussian on each compact set and
the summability above. For \(P=\pi/T\) it obeys
\[
     F(z+1)=F(z),\qquad
     F(z+iP)=(-1)^k e^{TL P^2+\omega P}
                          e^{-2\pi i Lz}F(z).
                          \tag{G17}
\]
The diagonal parity factor is harmless but follows from the
half-heat at the two ends. If \(F\not\equiv0\), integration
of \(F'/F\) around a period rectangle avoiding zeros counts
exactly \(L\) zeros with multiplicities: the vertical sides
cancel and the horizontal logarithmic derivatives differ
by \(2\pi iL\).

Take representatives \(z_1,\ldots,z_L\) of these zeros
modulo the periods with \(|\operatorname{Im}z_j|\le P/2\).
The elementary product
\[
  \Theta(z)=(1-e^{2\pi i z})
        \prod_{n\ge1}(1-e^{-2\pi nP} e^{2\pi i z})
                     (1-e^{-2\pi nP} e^{-2\pi i z})
\]
is entire with simple zeros on the period lattice. It is
one-periodic and obeys
\(\Theta(z+iP)=-e^{-2\pi i z}\Theta(z)\) by shifting the
product. The quotient of \(F\) by
\(\prod_{j=1}^L\Theta(z-z_j)\) has no zeros or poles and
has constant multiplicative factors under both periods.
Its logarithmic derivative is entire doubly periodic and
therefore constant. The quotient is a nonzero constant
times \(e^{2\pi i n z}\) for some integer \(n\). On the
real axis we obtain, with some \(A_F>0\),
\[
    C_0^{-L}|p(e^{2\pi i x})|
      \le |F(x)|/A_F\le C_0^L|p(e^{2\pi i x})|,
                 \qquad \deg p=L .                 \tag{G18}
\]
Indeed use the first factor of each theta function as
one polynomial factor and absorb scalar constants into
\(A_F\). The remaining factors and their reciprocals
are bounded uniformly on \(|\operatorname{Im}z|\le P/2\)
because \(P\) lies in a fixed compact positive interval.

For a polynomial of degree \(L\) the sequence
\(h(u)=p(e^{2\pi i\theta(u)})\) satisfies a recurrence
of order \(L+1\) in each coordinate with all roots of modulus
one. Independently of possible coincidences and small divisors,
\[
 |h(u)|\le
    \exp\!\left(C_d(L+1)
                \log(2+L+\|u\|_\infty)\right)
       \max_{\|w\|_\infty\le L}|h(w)|.
       \tag{G19}
\]
Indeed on a positive coordinate ray the generating series
has denominator \(\prod_{j=0}^L(1-\alpha_j Z)\) with
\(|\alpha_j|=1\). The numerator through degree \(L\)
is bounded coefficientwise by \(2^{L+1}\) times the first
\(L+1\) values in maximum modulus. The reciprocal denominator
has coefficient bound \(\binom{n+L}{L}\) at degree \(n\).
Use the reversed roots on negative rays and iterate over
coordinates. No division by distances between roots occurs.

Equations (G18)–(G19) give the same estimate for
\(|F(\theta(u))|\) with an adjusted \(C_d\), also if \(F\)
vanishes identically. After restoring the damping
\(e^{-\tau LQ'(u)}\), the comparison to the maximum of
the damped values over \(\|w\|_\infty\le L\) costs at most
\[
     \exp\!\left(C_1 L\log(2+L+\|u\|_\infty)
                         +C_2 L^3-c_3 L\|u\|_\infty^2\right).
\]
For \(\|u\|_\infty>C L\) with \(C\) fixed large the sum
of the squares of this bound is below \(1/8\) at all
large \(L\). Bound the local maximum squared by the sum
of squares in that box. Integrating over \(\omega\) uses
Parseval in \(j\), since the extra factor
\(e^{-i\omega\theta(u)}\) has modulus one, and summing
over diagonals \(k\) gives (G15). In dimension one there
is no tail of lines to estimate.

### 7.2. Rectangles with a uniform heat time

Use the ordered family of [RH §§6.1–6.3](review-heat-infinite.md)
with \(D_j(u)\) in each line, the same even-length reversal
sums of compositions of weight \(m\), and the same right
padding \(b\). Its implementation has **exact** length
\(L=1+b+m\) with coefficients independent of the line:
assign the composition letters to weakly increasing
intermediate indices, merging every equal-index block
into one heat power with the prescribed factorial and
endpoint weights. Its dimension is at least \(2^{m-3}\)
by restricting to the line \(u=0\), where the Gaussian
independence proof of RH applies verbatim.

In the notation of RH a member of this whole span has on
line \(u\) the form
\[
   1_{i>j} a^{i-j}\sqrt{D_i(u)D_j(u)}\,D_j(u)^b P_u(i,j).
\]
The ordered interval identities imply
\[
       P_u(i,i)=0,\qquad P_u(j,i)=P_u(i,j),\qquad
                       P_{-u}(-j,-i)=P_u(i,j).
\]
The last equality uses \(D_{-j}(-u)=D_j(u)\), so it interchanges
the two reflected lines. Retain the lines of (G15)'s central
box and replace \(1_{i>j}\) there by \(1_{i+\theta(u)\ge0}\).
On an added entry \(0\le i+\theta(u)<j+\theta(u)\) the
ratio to its transposed entry is bounded by
\[
                     (e^{-Tb}/a^2)^{j-i}.
\]
On a removed entry \(j+\theta(u)<i+\theta(u)<0\) the
ratio to the reflected transpose on line \(-u\) is at most
\(e^{-Tb(i-j)}\). These follow by subtracting squares.
Choose \(b\) so both ratios are at most \(1/4\) uniformly
in the compact time interval and finite list of possible
tail parameters. The two comparisons are injective separately
and the line box is invariant under negation. Thus the
squared Hilbert–Schmidt error is at most \(1/8\) of the
original squared norm on the retained lines. Including the
discard in (G15) costs at most \(1/4\) of the total squared
norm.

The unmasked matrices in the central box have the exact
deconcatenation of RH11 on each line. For each split
weight \(p=0,\ldots,m\) use the direct sum of the endpoint
spaces there over those lines. Their ranks are at most
\(C_4 L^{d-1}2^p\) and \(C_4 L^{d-1}2^{m-p}\), respectively.
The spaces are nested on either side. The corresponding
rectangle projections thus commute, and the sum of the
squared projections of every Hilbert–Schmidt unit member
of the original family is at least \(3/4\). For a basis
of the selected span, (RH2) with the **cyclic norm** in
place of the jump count gives
\[
        \tfrac34\,2^{m-3}
          \le \lambda\, C_4(m+1)L^{d-1}2^{m/2}.
\]
This proves (G13). All constants besides the synthesis
coefficients can be chosen uniformly on the stated compact
interval. In particular the nonrectangular case has not
required any uniform lower bound on the differences of
transverse phases.

## 8. Consequences without stationary concentration

For any one sensor in the residual set for
\(g(N)=\exp(\sqrt N)\), every prescribed polynomial ball bound
\(V\), and each compact positive interval \(I\), (G1) gives
a **common finite length** \(N\) with
\(\inf_{t\in I}\lambda_N(t,p)>2 V(N)\). At each time in
the interval the argument of
[RH §7](review-heat-infinite.md) gives a strictly positive
directional forecast dimension rate for any such realization,
at least
\[
          \frac{\log(\inf_{t\in I}\lambda_N(t,p)/2)
                    -\log V(N)}{N}.
\]
For arbitrary flat spectra the centering step there can use
the polynomial filter of [MA](matrix-time.md), replacing the
circle growth of the distinct energies by the lower bound
\(\lambda_j^{\rm energy}\ge c j^{2/d}\) from the lattice
point count. A degree \(O(k^{d/(d+2)})\) at repetition \(k\)
is still sublinear. The stationary output has uniform heat
mixing at every one of these times. The same rate divided
by \(2A\) applies to the spatial shift hull on a line of
fixed index bandwidth \(A\). These statements are necessary
conditions. They do not remove (AC2) from the impossibility
of finite-dimensional directed placement.

## 9. The same residual set works for every flat metric

We spell out the extra uniformity argument because both the
integer relations among the polar entries of \(Q\) and the
multiplicities of its energy levels can change with \(Q\).
The sensors use fixed Fourier coordinates on the underlying
real torus. Absorb the time into the form for the algebraic
argument if desired.

In Section 2 the finite support \(S\) has linear symmetry group
\(\{\pm I\}\) independently of \(Q\). The direction spaces in
(G3) are rational and independent of \(Q\), by invertibility
of the polar matrix. In particular the integral normals needed
in (G9) can be taken identically as the form varies. The offset
constants there depend continuously on \(tQ\), so the divided
generators have the same joint extension for metric variations.
Every other coefficient in a finite witness can again be frozen
at its center \((Q_0,t_0)\).

Choose \(2d+1\) perturbing exponents instead of \(2r+1\).
For a sequence of positive forms \(Q_n\) and times \(t_n\),
use Section 3's field, with \(Q\) now the matrix of the
classes of the entries of \(Q_n\). Positive definiteness
holds there by the coordinatewise Cholesky factorization.
The real homomorphism on absolute values now uses
\([\exp(-t_n c_n)]\) for each real class \([c_n]\).
The same component maximum and path argument proves (G2)
over that field, with integer exponents as before.

In Sections 4–5 form the subgroup
\[
             \Lambda=\{[B_{Q_n}(v,w)]:
                                  w\in\mathbb Z^d\}
\]
of the ordered real field. This is a finitely generated
torsion-free group of rank at most \(d\). Choose an integral
basis, each member represented by a **fixed** integer \(w\).
The preceding Laurent arguments work with these basis
elements. Distinct elements have distinct exponential classes.
A nonzero integral character on the input torus remains
nonconstant by nondegeneracy of \(Q\). For the choice of an
isolated perturbation parameter, the rational span of
\([t_n]\Lambda\) has dimension at most \(d\), so the original
\(2d+1\) fixed independent real exponents suffice also here.

Each exponent identity in this calculation involves only
finitely many relations in \(\Lambda\), all valid on one
ultrafilter set. The chosen basis need not specialize to a
basis of the individual subgroups. Extra relations on an
individual torus do not destroy an equality of the formal
Laurent polynomials after substitution. Thus the finite
uniform word and padding bounds for (G12) hold also over
varying metrics by the same contradiction argument as in
Section 3.

In Section 7 the constants for \(b_1,T\), the upper and lower
bounds for the Schur complement \(Q'\), and all convergence
estimates in (G15) are uniform on compact positive families.
Most importantly (G19) is uniform even as some of the unit
roots merge. Hence the same \(N\) in (G13) works throughout
such a compact family. All finite words vary continuously in
Hilbert–Schmidt norm as functions of \(Q,t,p\) there, by
uniform Gaussian domination. The finite-cover argument of
Section 6 now proves the open dense sets with the infimum
taken over
\[
                j^{-1}I_d\le Q\le j I_d,\qquad
                            j^{-1}\le t\le j .
\]
For simultaneous cyclicity require, for a fixed Fourier basis
vector and tolerance, approximation at **every** parameter
in the same compact family by some finite word combination.
This is open by a finite subcover, and dense because each
background of Section 2 has the individual shifts at every
parameter. Intersect over the countably many basis vectors,
reciprocal integer tolerances and \(j\). This proves the
simultaneous version of Theorem G.
