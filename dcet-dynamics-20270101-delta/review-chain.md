# Single-time subgroup chains and the sharp circle selector

The sublinear selector, packing exclusion and gradient extension
in [chain-cut §§6–8](chain-cut.md) check out under the stated
hypotheses. Sections 1–3 below make the key uniformity and projection
points explicit. Section 4 gives an independent sharp result. On
the circle with the first band, the shortest selector on frequencies
through \(m\) has length \(\Theta(m^{1/3})\) if different terms
can use different numbers of the one measured heat step. With a
common elapsed length the exact order is \(\Theta(\sqrt m)\).
Section 7 gives the sharp tradeoff for every allowed number of
elapsed lengths. Section 5 extends the upper bounds to any quadratic
ladder with one tridiagonal mark, including cosine alone. Section 6
gives sharp partial-rank placement on spheres.

## 1. The sublinear selector

Use the notation of [chain-cut](chain-cut.md). The spectral
interpolation in §§2–4 there is taken as an input to this audit.
The order of quantifiers in §6 is enough for the sublinear claim.

* At a fixed repetition number \(b\) and with all partial shifts
  of the expanded mark lists included, the kernels \(N_u\) live
  in the same rational coordinate space. The target kernel has
  codimension \(\dim\bar V\). Every alternative kernel has at most
  that codimension. Once \(N_u\subset N_a\), equality follows.
  Agreement of affine constants must be tested on a basis of
  \(N_u\) as well as on any extra obstruction; the stated list
  includes both. Positivity of the heat multipliers permits
  logarithms without any modular ambiguity.
* The surviving prefixes indexed by \(I\) span modulo the radical.
  The integer combinations in the torus interpolation may be fixed
  using only these initial tuples, independently of \(b\). The
  Laurent exponents in the original normalized coordinates therefore
  have bound \(O(m)\) with an absolute leading constant for the
  fixed problem. All fixed-shift enlargements of the window from
  the preparation can be absorbed in \(2m\) for sufficiently large
  \(m\) at this \(b\).

* On the surviving tuples (CC5) compresses each exponent \(v\)
  by Euclidean division \(v=bq+s\) even for negative \(v\).
  The cost after clearing denominators is proportional to the sum
  over positions of the maximal required negative power at **that**
  position, plus the positive degree. The finitely many endpoints
  cost \(O(m/b+1)\); all internal positions together cost \(O(b)\).
  On killed tuples the substituted factors need not reproduce the
  original values. The annihilating factors still vanish individually
  and clearing denominators multiplies by a nonzero monomial.
* Inserting powers at all test projections preserves the target
  on the constant. This is a statement about the **sum** of the
  lists. For one fixed inserted monomial the heat factors adjacent
  to each numerical projector act by the prescribed scalar, by
  induction up the projected calculation. No hypothesis that every
  uncancelled raw mark path separately has target energies is needed.
  All factors are normalized back to one at the target.
* For a fixed \(b\), the bounded-input kill and the true mark count
  are bounded independently of the growing window. Consequently the
  support of \(U_m^*U_m1\) is contained in that window eventually.
  This justifies the return to a self-adjoint selector and taking
  a limsup in \(m\) before increasing \(b\).

## 2. Pointwise rows and the critical packing exclusion

Take the site Hilbert space with its stationary mass and omit
zero-mass sites. No positive-mass site can send mass to the omitted
sites by stationarity and nonnegativity. Reversibility identifies
formal adjoints with Hilbert adjoints for the heat step and the
original real multipliers. Conjugate coefficients on reversing
complex lists. The continuum identity
\(S_{Cm}A_i^*A_j1=\delta_{ij}1\) gives zero squared norm of the
difference on the site side, using only the measured words:
the leftmost heat padding on the selector separates the two
halves of its squared norm, and the heat padding on \(A_j\)
separates the two lists inside a half. Thus the identity holds
at each remaining site individually.

At a fixed \(x\) the coefficients of the row of
\(\widetilde S_{Cm}\widetilde A_i^*\) give linear combinations
of the rows \(((\widetilde A_j1)(y))_j\) equal to the \(i\)-th
coordinate row. Only the jump radius \(a_m+s+1\) is used when
\(i\le w_s\), thanks to the nested basis. Finite support follows
from separated placement and bounded jumps. This establishes the
common coordinate subspace in every good grid cell, even though the
coefficients of its representation may depend arbitrarily on \(x\).

At side \(l\ge32A(a_m+2)\) with \(l\le10Am\), the choice
\(s=\lfloor l/(16A)\rfloor\) obeys \(s\le m\) and
\(A(a_m+s+1)<l/4\). The site neighborhood fits inside the good
cell and within the outer cube. A shift uniform in the largest
cell gives a uniform shift modulo every smaller side. The expected
loss per level is at least
\(c_2l^d(\mathbb E\#\mathrm{good}-\#\mathrm{parents})\)
with the deterministic upper bound on the last count. Summed
losses telescope for each shift on the **same restricted row
family**, so linearity of expectation is enough. The number of
levels tends to infinity since \(a_m=o(m)\). This confirms the
strict exclusion without a concentration or conditioning assumption.

## 3. The full-rank gradient extension (CC6)

### 3.1. Leading vectors

For \(L=-\Delta\) the half double commutator in §8 is precisely
multiplication by the gradient pairing. All formal calculations
are on finite representative sums, hence within a common algebraic
domain. Under the scalar-block hypothesis \(L\) preserves the
finite support property. This is also true at each intermediate
stage of the fixed differential lists.

The pullback to \(Y=\prod G_j\) must be by multiplication of the
group coordinates. The separate encoding (NH10) used to estimate
multiplicity is not needed for multiplicativity. For clarity, a
matrix coefficient built from successive intertwiners \(C_j\)
pulls back to a coefficient of

\[
    \pi_0(g_0)C_0\pi_1(g_1)C_1\cdots C_{s-1}\pi_s(g_s)w,
                         \qquad w\in V_s^H ,
\]
by moving the subgroup actions past the intertwiners. This uses the
connected factors \(G_0,\ldots,G_s\), without requiring \(H\)
itself connected. Different joint labels give different product
types. In a single product-type coefficient space, each of the two
extremal weight lines is one dimensional. Their paired coefficient
on the Cartan product multiplies exactly, by choosing the unit
highest tensor and its dual. If the joint labels denote dual
weights, the corresponding fixed extremal choice is made on the
opposite side. Components strictly below the Cartan sum cannot
contribute that coefficient.

For the unipotent translates, one fixed order of the negative
root vectors on a highest line (positive on a lowest line) gives
spanning monomials by ordered enveloping-algebra expansion. The
degree bound follows by the decrease in weight height on the
semisimple parts; the centers require no variables. Translating
both arguments independently on the product group before reading
the coefficient detects the entire product-type block even when
the original subspace in it has high multiplicity. These translations
need not preserve that original subspace. They do preserve the type
and they commute with taking products in the sense of pullback.
Passing to complex root exponentials uses only finite matrix
coefficients and the identity theorem on the real form. Thus
the translated polynomial of the product is the product of the
translated polynomials. Echelon elimination in the finite degree
bounds is legitimate, and \(d\) rationally independent additive
exponents follow from the stated \(M^d\) count.

One can avoid the unipotent expansion altogether for this particular
step. The following alternative uses just a real torus frequency
and the leading-label filtration.

Take a maximal torus \(T_Y\) of the product group. Choose finitely
many one-parameter circles with velocities forming a basis of the
Lie algebra of \(Y\); these exist by conjugating integral bases of
maximal tori, since every element of a compact Lie algebra belongs
to a maximal torus algebra. Let \(l(s),r(t)\) be two independent
products of these circles. Their images contain neighborhoods of
the identity by the inverse function theorem. For each representative
function on \(Y\), pull back along
\[
                         (s,h,t)\mapsto l(s)\,h\,r(t),
                                 \qquad h\in T_Y .
\]
This is a multiplicative injection into Laurent polynomials on
finitely many circles. Type size \(O(M)\) gives all frequencies
\(O(M)\), by the weight bound applied to each individual circle.
Order the \(h\) frequencies first, lexicographically with a
positive-on-simple-roots functional first, then the remaining
frequencies by any additive total order. Use the convention in
which the top \(h\) frequency of a given block is its joint
label; the dual map, if needed, is a fixed linear change preserving
the dominant order after the corresponding change of coordinates.
That frequency has a nonzero coefficient polynomial in \(s,t\)
for every nonzero single block. Indeed at the highest weight the
torus projector in the irreducible is rank one, and its translates
on both sides span all matrices, by irreducibility and analyticity
on neighborhoods. All other frequencies are lower in that type.

The leading exponent of this full Laurent polynomial therefore has
the required label first and is additive. An energy projection
retaining the whole leading type leaves that exponent unchanged.
This gives a real-group-coordinate verification of §8.1, including
the nonvanishing in (CC4).

### 3.2. The finite seed and continuing the chamber

Here is a way to check the algebra in §§8.2–3 without extending
a possibly degenerate real bilinear form to an inverse. Put
\(Q(v)=B(v,v)+\ell(v)\). For each surviving choice of the initial
shifts one has
\[
       2B(x,u_i)=2B(p,a_i)+Q(a_i)-Q(u_i),\qquad i\in I .
\]
All the data on the right after the first term are fixed numbers.
Deficient \((\bar u_i)\) are removed by nonzero rational relations
as in §3. For the others solve in their rational basis: this is
precisely (CC7) with
\(k(\bar u_i)=(Q(a_i)-Q(u_i))/2\).
There are finitely many pairs \(P,k\) even if many initial labels
\(x\) attain a given energy. The full lifts \(u_i\) belong to a
fixed finite set, which is relevant if \(\ell\) does not vanish
on the radical.

At a later position in the fixed template let \(U,D\) be the
cumulative actual and target displacements so far. Equality of
the next energy increments for actual \(v\), target \(d'\),
rewrites by (CC7) as
\[
   2B(p,P\bar v-\bar d')
     =Q(d')-Q(v)+2B(D,d')-2B(U,v)-2k(\bar v).
\]
Before fixing \(p\), the right-hand possibilities form a fixed
finite set. A nonzero rational class pairs nontrivially with some
rational vector by the very definition of the rational radical.
Hence choosing the positive integral combination \(\rho\) outside
all the stated hyperplanes and then large \(T\) works **simultaneously**
for the seed. No real nondegeneracy is required.

For the repeated runs one needs two coincident **full**
increments in a run, exactly as stipulated. If their starting
positions differ by \(j\) steps, the difference of actual starting
labels has class \(jP^{-1}\bar d'\); equality at the two steps
cancels \(Q(v)\) exactly. Polarization on the basis and pair sums
gives preservation of \(B\). Only now can (CC7) be propagated
as (CC9). In particular the argument does not assume that a
single generic energy shell separates all joint labels.

After the seed the drift at step \(a,b'\) has the form
\((T+aL_0+b')\rho+O(1+a)\). The finite set of nonzero pairings
with \(\rho\) has a positive minimum in absolute value. Choose
\(L_0\) to dominate the linear error in \(a\), also avoiding the
finitely many roots of the independence minor, and then \(T\)
to dominate the remaining constants. The partial increments
inside a copy of the word for \(\rho\) have a bound depending
on that already chosen word. Changing \(L_0,T\) introduces no
new one-step increments.

For each one prescribed choice history, all active labels before
the next multiplier have energy \(E(p')\). Their translated energies
at any intermediate displacement \(w\) belong to
\[
       \{E(p')+2B(p',P\bar w)+2k(\bar w)+Q(w)\}_{P,k,w}.
\]
In this formula the union over \(w\) includes partial displacements
of the original differential expressions. It is not restricted to
the support of the completed multiplier. Its cardinality is bounded
independently of the history length. The coefficients interpolating
\(L\) and identities can depend on the already prescribed choices;
the column count asks for a list per column, not a single simultaneous
interpolation for all columns.

Every projected multiplication retains the full leading block
and hence the finer exponent. Once the \(d\) block increments are
independent, different count vectors produce independent columns
at linear cost. All these operations end with a positive power of
the measured heat, allowed by the final numerical projection.
This verifies (CC6) without inserting gradient observables as new
measured letters.

### 3.3. A partial-rank variant

The full differential-rank assumption in (CC6) is sufficient but
not essential to both parts of the proof. If the gradient algebra
has differential rank at least \(k\ge1\) at one point, and its
leading labels span \(\bar V=V/V^\perp\) **over the rationals**,
then the same argument gives \(n\ge k\) with (AC2) and
\(n\ge k+1\) for reversible placement without (AC2). One can
also assume directly the existence of \(k\) independent finer
leading vectors in the algebra instead of its differential rank.

In fact select \(r'=\dim\bar V\) leading labels whose classes
form a basis. In §§3–4, 6 and 8 of chain-cut use only those
\(r'\) initial positions and their independent cumulative
classes. The integer combinations for interpolating coordinates
of \(W^\perp\) need only reproduce those vectors modulo \(V^\perp\).
Every forbidden hyperplane from a rational relation has defining
functional \(B(\cdot,v)\), so avoidance still works in the positive
orthant of the selected representatives. The constant-target
selector on the full window is unchanged, since the bounded
intersection with a coset of \(W\) uses the full lattice, not the
span of the chosen shifts. The \(M^k\) rank count gives the \(k\)
fine exponents, and all subsequent growth and packing calculations
use \(k\). Section 6 below gives examples with an arbitrarily large
gap between \(k\) and the dimension of the ambient manifold.


## 4. Sharp selector cost on the circle

Take normalized length on the circle, \(K e_j=e^{-t j^2}e_j\),
\(e_j(x)=e^{ijx}\), with fixed \(t>0\). A list is a finite linear
combination of words in \(K\) and measured multiplications with
at least one heat between adjacent multiplications. Its length is
the largest total number of single heat steps in a term. The
selectors made below have heat at both ends. We ask that on
\(F_m=\operatorname{span}\{e_j:|j|\le m\}\) the resulting operator
be exactly projection onto constants. Coefficients and the number
of terms are unrestricted.

**Theorem.** With marks \(1,\cos x,\sin x\) the least selector
length is \(\Theta_t(m^{1/3})\). If every summand must have the
same elapsed length, the order becomes \(\Theta_t(\sqrt m)\).
The lower bounds hold for any fixed marks of bounded trigonometric
degree. The upper bounds hold for self-adjoint selectors, also
for operators of the form \(U^*U\) with the same order of cost.
There is no assertion of numerical stability.

### 4.1. A discrete determinant

Write \(q=e^{-2t}\in(0,1)\). Take \(H\) strictly increasing
nonnegative integer heat lengths and the columns
\[
                 q^{h x^2/2}\cosh(2t a x),\qquad 0\le a<A,
                                                               \tag{J1}
\]
for each such \(h\), giving \(N=HA\) columns. If \(N\ge2\)
and the row positions \(0\le x_1<\cdots<x_N\) are integers with
\[
                 x_2\ge 4A+C_t\log(2N),                        \tag{J2}
\]
then the square matrix is nonsingular for a sufficiently large
constant \(C_t\).

Group the determinant expansion by assigning exactly \(A\) rows
to each length \(h\). For each assignment the determinant factor
for one length uses the polynomials
\(\cosh(2t a x)=T_a(\cosh(2t x))\) of degree \(a\).

Thus it is the usual Vandermonde determinant up to fixed
nonzero leading coefficients. For \(y>x\ge0\),
\[
             \cosh(2t y)-\cosh(2t x)
                     =\tfrac12 q^{-y}(1-q^{y-x})(1-q^{y+x}).
\]
Apart from an assignment-independent factor, the absolute value
of each grouped summand is \(q^{E}\) times a correction, where
\[
 E=\tfrac12\sum_i h_i x_i^2
            -\sum_{\substack{i<j\\h_i=h_j}}x_j,\qquad
 \mathrm{correction}=
        \prod_{\substack{i<j\\h_i=h_j}}
           (1-q^{x_j-x_i})(1-q^{x_j+x_i}).
\]

Consider adjacent rows \(x<y\) with lengths \(h<h'\), and interchange
their assigned lengths to sort into decreasing order. For the first
sum in \(E\) this decreases the exponent by at least
\((y-x)(x+y)/2\). In the second sum only the earlier rows of the
two groups can affect the change, which in absolute value is at most
\((A-1)(y-x)\) by subtracting their counts. The ratio of the two
corrections is bounded by a constant depending only on \(q\),
in either direction. Indeed for a single row and its partners
each positive difference occurs at most twice and each positive
sum at most once, so its factor is bounded below by
\(\prod_{j\ge1}(1-q^j)^3>0\). Only pairs involving the moved
rows matter. By (J2) the unsorted assignment therefore costs at
most \(1/(4N)\) times the sorted neighbor in absolute value.

There is just one completely sorted assignment. Assignments at
inversion distance \(j\) from it number at most \(N^j\), by reversing
a sequence of adjacent swaps. Consequently all other summands
together have absolute sum less than the magnitude of the sorted
summand. This proves (J1)–(J2). It includes a row at zero and
uses no lower bound on the determinant beyond nonvanishing.


### 4.2. The lower bound

Suppose all marks have frequencies bounded by \(D\) and a selector
has length \(L\). At the input mode \(x\in\mathbb Z\), each path
through a word of \(h\le L\) heat steps visits frequencies \(x+s_i\)
at those steps, with integer \(|s_i|\le D(L+1)\) because there
are at most \(L+1\) multiplications. A path returning to \(x\)
contributes a fixed coefficient times
\[
          \exp\left(-t\sum_{i=1}^h (x+s_i)^2\right)
             =c\,q^{h x^2/2+a x},\qquad a=\sum_i s_i .
\]
Taking the even part of the diagonal entry leaves a linear
combination (J1) with \(A=1+D L(L+1)\) and lengths \(0,\ldots,L\).
This function equals one at zero and vanishes at \(1,\ldots,m\).
By the determinant just proved it cannot vanish on \(N\) consecutive
positive integers starting above the threshold (J2). Thus
\(m=O_{D,t}((1+L)^3)\). If only one elapsed length is used,
division by its Gaussian leaves a polynomial of degree at most
\(D L(L+1)\) in \(\cosh(2t x)\), giving \(m=O_D((1+L)^2)\).
The case of constant marks alone yields no selector for \(m>0\).

### 4.3. Attaining both bounds

A path with \(h\) heat steps and shifts \(0,\pm1\) between them
starts and ends with displacement zero. Its integer area
\(a=\sum_i s_i\) can be any integer from 0 through
\(\lfloor(h-1)^2/4\rfloor\). Indeed the largest tent
\(s_i=\min(i-1,h-i)\) has that sum. Lower a positive maximum
by one repeatedly; all neighboring differences remain bounded by
one. For the opposite area reflect the path. Unit and complex
marks \(e_{\pm1}\) implement the individual shifts exactly.

Divide each path by its factor \(\exp(-t\sum s_i^2)\), independent
of the input frequency \(x\), and average the reflected
pair. This gives every diagonal multiplier (J1) in the area range.
The reflected paths are conjugate, so real signed combinations
of the original marks suffice. Consecutive heat steps are realized
with the unit between them.

With common elapsed length choose \(h\) sufficient for area \(m\).
One polynomial in \(\cosh(2t x)\) of degree \(m\), vanishing at
\(x=1,\ldots,m\) and normalized at \(x=0\), then solves the problem.

With variable elapsed lengths put
\[
 n=\lceil(m+1)^{1/3}\rceil,\quad H=n,\quad A=n^2,\quad N=HA,\quad
 M=\lceil4A+C_t\log(2N)\rceil .
\]
Choose \(H\) consecutive positive lengths starting at
\(h_0=1+\lceil 2\sqrt{M+A}\rceil\). By the determinant lemma
the columns (J1) can interpolate data one at zero and zero at
\(M+1,\ldots,M+N-1\). Multiply the entire expression by a
polynomial in \(\cosh(2t x)\) vanishing at \(1,\ldots,M\) and
normalized at zero. For each length the resulting polynomial
has degree at most \(M+A-1\), still within the available area.
Thus it is implemented termwise using the same \(H\) lengths.
The maximum length is \(O_t(n)\). The final multiplier is real
and even, hence self-adjoint; composing it with itself gives
a positive selector if desired. This proves the claimed orders.


## 5. One tridiagonal mark is enough for the upper bounds

The ability to measure the two Fourier directions separately
is unnecessary. We give a construction on any graded Hilbert
space
\[
              {\cal H}=\bigoplus_{j\ge0}{\cal H}_j,\qquad
              {\cal H}_0=\mathbb C1,\qquad
   L|_{{\cal H}_j}=(A j^2+B j)I,\quad A>0,\quad B>-A .
\]
Use the unit and a bounded self-adjoint measured operator \(M\)
tridiagonal in those grades, allowing a diagonal part. Assume
\[
       P_N M P_{N-1}M\cdots P_1 M1\ne0\qquad(N\ge1),             \tag{J3}
\]
where \(P_i\) is the orthogonal projection to grade \(i\).
Then at every one fixed step \(e^{-tL}\) there are constant
selectors on grades \(0,\ldots,m\) of length \(O_t(m^{1/3})\)
with variable elapsed lengths and \(O_t(\sqrt m)\) with common
length, with constants also depending on \(A,B\). No control of
the nonzero matrix elements beyond (J3) is required. In particular
the circle with only \(1,\cos x\) attains both sharp orders in §4.

### 5.1. Selecting the orientations

Set \(\eta=B/(2A)>-1/2\), \(x=j+\eta\), \(q=e^{-2tA}\).
Absorb the common factor \(q^{-\eta^2/2}\) of the one-step
multipliers into scalar coefficients. At an input grade \(j\),
a grade displacement \(s\) has multiplier \(q^{(x+s)^2/2}\).

Fix a height \(p\ge1\). Make \(2p\) copies of \(M\) with
prescribed increments \(d_i=1\) for \(1\le i\le p\) and
\(d_i=-1\) for \(p<i\le2p\). Let \(S_i=\sum_{k\le i}d_k\),
\(S_0=0\). These increments are instructions for a filter, not
an assumption on the grade path. At each of the \(2p+1\) slots
including both ends, denote the actual one-step multiplier by
\(H_i\) and put \(R_i=H_i/H_{i-1}\). Multiply the path expansion
by the Laurent polynomial
\[
 {\cal B}=
    \prod_{i=1}^{2p}(R_i-1)
    \prod_{i=2}^{2p}
       \big(q^{d_iS_{i-1}-(1+d_i)/2}R_i R_1^{d_i}-1\big).
                                                               \tag{J4}
\]
The first product removes every zero increment. Let \(\sigma=\pm1\)
be the first actual increment and put \(y=\sigma x\). If the path
has matched \(\sigma d_i\) so far, a next correct increment gives
\[
   R_1=q^{y+1/2},\qquad R_i=q^{d_i(y+S_{i-1})+1/2}.
\]
The other nonzero increment has ratio
\(q^{-d_i(y+S_{i-1})+1/2}\) and makes its factor in the second
product zero. Thus only the two oriented out-and-back paths survive,
ending in the original grade. Impossible negative grades give
no contribution. On a surviving path the filter is a scalar
\(F_p(y)\), independent of the heat exponents used to clear
denominators.

At \(j=0\) only the upward path occurs. Its first factors
in (J4) do not vanish since the energies strictly increase with
grade. The remaining factors there are
\(q^{2d_i(\eta+S_{i-1})}-1\), nonzero because
\(S_{i-1}\ge1\) for \(2\le i\le2p\). Thus \(F_p(\eta)\ne0\).
The operator coefficient of the upward loop on grade zero is the
square of the norm in (J3), by self-adjointness.

### 5.2. A full area interval at each of many lengths

Use the fixed clearing monomial
\[
                 \left(\prod_{i=0}^{2p} H_i^3\right)
                              (H_0 H_1)^{2p+2}
\]
multiplying (J4). The exponents of \(R_i\) for \(i\ge2\) lie in
\([0,2]\), that of \(R_1\) has absolute value at most \(2p\),
so every resulting \(H_i\) exponent is at least one. Each term
has the same total degree \(h_0=3(2p+1)+4p+4\) since all ratios
have degree zero. Its implementation by positive measured steps
is therefore valid. On the oriented path the clearing monomial
has total area
\[
                a_0=3\sum_i S_i+2p+2=3p^2+2p+2 .
\]
Add \(l\) more steps at any slots. The extra area can be every
integer \(0,\ldots,p l\) since all heights \(0,\ldots,p\) occur.
After normalizing the scalar factor \(q^{\sum n_i S_i^2/2}\)
from the clearing and extra monomial with exponents \(n_i\),
the result on grade \(j\) is
\[
        \sum_{\sigma=\pm1} B_{j,\sigma} F_p(\sigma x)
              q^{(h_0+l)x^2/2+(a_0+a)\sigma x},\qquad
                              0\le a\le p l .                   \tag{J5}
\]

Here \(B_{j,\sigma}\) is the product of the fixed grade-to-grade
maps along that oriented loop, zero for an impossible loop.
They can be matrices and are independent of \(a,l\). The area
shift in (J5) can be centered at any \(A_0\) with the desired
symmetric frequency range contained in \([a_0,a_0+p l]\).
Thus for every polynomial \(P\) of degree at most \(R\) with
\(2R\le p l\), taking \(A_0=a_0+R\) gives the operator
\[
      \left(\sum_{\sigma=\pm1} B_{j,\sigma}F_p(\sigma x)
                               q^{A_0\sigma x}\right)
            q^{(h_0+l)x^2/2}P(\cosh(2tA x)).                  \tag{J6}
\]
The first factor is common to every choice of \(l,P\) at fixed
\(p,R\), and is nonzero on grade zero. No division by a coefficient
at another grade is needed.

For the common-length bound take \(R=m\) and \(p,l=O(\sqrt m)\).
The polynomial in (J6) has roots at the \(m\) undesired values of
\(\cosh(2tA(j+\eta))\), distinct from the desired value because
\(\eta>-1/2\). Normalize the grade-zero output to one.

For variable lengths use \(p=\lceil(m+1)^{1/3}\rceil\), \(H=p\)
and \(p^2\) powers in (J1). The large starting threshold for
interpolation is \(M=O_t(p^2)\), enlarged by a constant depending
on \(\eta\). Use row positions
\[
                    |\eta|,\quad j+\eta,\quad
                   M+1\le j\le M+p^3-1 .
\]
The proof of (J2) holds without change for nonnegative real rows
separated by at least one, since the \(j\)-th neighbor on either
side is at distance at least \(j\) and sums dominate differences.
Choose \(R=M+p^2\) and \(p\) consecutive \(l\)'s starting at
\(\lceil2R/p\rceil\).

Interpolate at these separated rows as in §4.3, then multiply
all polynomials by the same factor removing the first \(M\)
undesired grades. The common factor in (J6) leaves the vanishing
intact, and normalization on grade zero completes the proof.

For the circle graded by \(|j|\), (J3) holds with \(M=\cos x\)
by the always-rising Fourier path. For the lower bound on this
single-mark problem use §4 directly. Even if only the reached
cosine subspace must be annihilated, at \(j>L+1\) a length-\(L\)
path cannot mix \(j\) and \(-j\), so the diagonal test in §4.2
still works after deleting the first \(L+1\) positive rows.


## 6. Sharp partial observations on high-dimensional spheres

On the unit round \(S^d\) observe \(1,x_1,\ldots,x_k\), with
\(1\le k<d\). The minimal separated dimension for stationarity
with (AC2) and bounded jumps is **\(k\)**, and the reversible
minimum without (AC2) is **\(k+1\)**, already for the words of
one positive time. The upper constructions work on compact intervals
of positive times and may retain the complete band of the reached
quotient. The omitted ambient eigenfunctions are not part of that
measured band. Thus the gap from \(d\) is unbounded.

For the lower bounds one can use §3.3: the harmonic degree is the
only label in the round rank-one decomposition, and
\(\Gamma(x_i,x_j)=\delta_{ij}-x_i x_j\) gives rank exactly \(k\).
For a direct proof, coordinate multiplication sends spherical
harmonics of degree \(j\) to degrees \(j+1,j-1\). This follows
by multiplying a homogeneous harmonic polynomial and subtracting
an appropriate multiple of radius squared times its derivative.
The first coordinate has nonzero always-rising path in every
degree, because \(x_1^j\) has a nonzero harmonic component of
degree \(j\): otherwise its homogeneous polynomial would be
divisible by the squared radius. The energies \(j(j+d-1)\)
and (J3) therefore give the \(O(m^{1/3})\) selector on all
degrees through \(m\).

From the constant one can individually reach at least a constant
times \(m^k\) independent polynomials at linear word cost. Indeed
compress at every multiplication to the next degree by interpolating
on the two possible energies. The top harmonic projections of the
monomials of total degree \(j\) in the first \(k\) variables are
independent. No nonzero such homogeneous polynomial can be divisible
by the full squared radius, as is seen by degree in any one omitted
variable. At each step discarded lower terms cannot reach the final
highest degree. Summing over \(j\le m\) proves the claimed count.
The alternating cut and the pointwise-row packing arguments now
give the two lower bounds.

**The upper bounds.** Let \(h=d+1-k\ge2\) and retain the
\(O(h)\)-invariant subspace for rotations and reflections of the
hidden coordinates. It is exactly the space of functions of the
observed point in the closed \(k\)-ball, since the group acts
transitively on each hidden sphere. The probability on this ball is
the pushforward of round probability. Coordinate multiplication and
the heat preserve the subspace. The induced heat kernel is continuous
and strictly positive: average the round kernel over the hidden
orthogonal group and descend the resulting invariant function in
each variable through the compact quotient map. Uniform convergence
and the polynomial eigenfunction supremum bounds used for the
round sphere carry over to this subspace. Explicitly the squared
pointwise sum of a full orthonormal basis in harmonic degree \(j\)
is constant by rotations, equal to the dimension by integration.
This polynomial bound suffices for every positive heat time.

There is a real orthonormal basis indexed by
\[
                     0=j_0\le j_1\le\cdots\le j_k .
\]
Use the nested Euclidean subspaces consisting of the \(h\)
hidden coordinates and the first \(i\) observed coordinates,
\(0\le i\le k\). At a single restriction from \(p+1\) coordinates
to \(p\) each harmonic degree \(j\) contains exactly one copy
of each smaller harmonic degree \(0\le i\le j\), counting the
equal degree too. Indeed, for a harmonic homogeneous polynomial
\(H_i(u)\) form
\[
 H_i(u)\sum_{b=0}^{\lfloor(j-i)/2\rfloor}
                 c_b |u|^{2b}x^{j-i-2b},\qquad c_0=1 .
\]
Harmonicity determines the remaining coefficients successively
because the Laplacian on the \(u\) variables supplies the nonzero
factor \(2b(2i+p+2b-2)\). These copies are independent by their
angular degrees and exhaust by ordinary homogeneous harmonic
decomposition in \(u\) with the same recursion. Iterating down to
the invariant degree \(j_0=0\) gives the list with one real basis
element per label and energy \(j_k(j_k+d-1)\).

Multiplication by a coordinate changes each \(j_i\) by at most
one. With respect to the corresponding nested angular variable
the multiplier is either constant or a degree-one harmonic times
a radial scalar. Different degrees are orthogonal in this variable,
so the two-degree rule applies at every stage. This gives bounded
displacement on a bounded-fiber grid of dimension \(k\). The observed
coordinates and the unit exhaust degrees zero and one of the quotient.
Polynomials in those coordinates are dense on the compact ball;
the finite spectral sums are reached as well by the preceding
top-degree argument or by polynomial generation and finite
interpolation.

For the directed upper apply [the spectral-grid construction
(C12)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) on this compact
quotient. All its spectral summability, positive kernel and complete
quotient-band tests were just verified. For the reversible upper use
[the orthogonal criterion](reversible.md) and
[Theorem S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) with graph growth
\(O((1+R)^k)\) and placement dimension \(k+1\). Equivalently
use the reached invariant subspace on the original smooth sphere;
the positive averaged kernel and bounded basis graph supply the
inputs to the construction in S. Only a reached eigenbasis adapted
to the observed band, positive low kernel and bounded high heat
tails are used there. Cubature can be taken on the sphere. The
invariant degree-one space consists precisely of the \(k\) observed
coordinates, with no other unretained reached degrees below them.
This justifies the constructions without assigning a smooth
manifold structure to the boundary of the quotient ball.


## 7. Exact tradeoff with the number of elapsed lengths

If at most \(h\ge1\) distinct elapsed lengths may occur among
the summands of a selector, the circle's sharp length becomes
\[
                \Theta_t\!\left(\max\{m^{1/3},\sqrt{m/h}\}\right).
                                                               \tag{J7}
\]
This holds also with only the cosine measured. Indeed in §4.2
there are now at most \(\min(h,L+1)\) groups, so a selector
requires \(m\lesssim_{D,t}(L+1)^2\min(h,L+1)\), irrespective
of the spacing of those elapsed lengths. For the upper bound
use \(H=\min(h,\lceil m^{1/3}\rceil)\) and
\(A'=\lceil(m+1)/H\rceil\) powers per group in the determinant
argument. Then \(M=O_t(A')\) suffices since \(A'\gtrsim m^{2/3}\).
In §5.2 take height \(p=\lceil\sqrt{A'}\rceil\),
\(R=M+A'\) and \(H\) consecutive extra lengths starting at
\(\lceil2R/p\rceil\). This costs \(O_t(\sqrt{A'}+H)\) and uses
only \(H\) elapsed lengths because the ratio filter is homogeneous
of degree zero. This last upper bound works on the whole quadratic
tridiagonal class. For a positive selector \(U^*U\), one can
begin with \(\lfloor(h+1)/2\rfloor\) consecutive lengths since
their sumset has cardinality at most \(h\). This preserves the
order in (J7).

The sharp lower bound explains why an unrestricted sublinear
selector is genuinely a different question from accelerating
the construction while demanding a fixed total elapsed time.
Only the number of repeated uses of the same measured step changes.
