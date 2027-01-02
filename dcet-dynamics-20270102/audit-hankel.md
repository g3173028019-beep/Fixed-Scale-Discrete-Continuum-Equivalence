# Intermediate powers and delayed crossings of the strict Hankel operator

Use the strict-past, strict-future convention of
[the infinite-support chapter](infinite-hankel.md) (IH).
[The intermediate-power chapter](middle.md) already attains
the intermediate powers with a binary alphabet and the sharp
coefficient with more channels. The main improvement here is
**the exact optimal coefficient with one binary entire sensor**
in §3. Section 1 supplies a separate determinant method for
the dense Fourier series, and §2 explains the weighted
operator comparison used for sharpness. Rational tails pay
at least an extra logarithm above the quadratic cost (§4).
Section 6 gives near-cubic equivalents with arbitrarily slow
loss of the cubic coefficient.

Section 7 fixes a single circle sensor whose predictive
coefficient cannot be determined by any bounded order of
observations, even allowing all schedules. It gives the
exact asymptotic order of first distinction and a quantitative
separation in total variation. The source, geometry and
positive heat tick all stay fixed.

## 1. Every intermediate exponent with a binary entire sensor

Fix the circle with \(K e_j=e^{-\tau j^2}e_j\),
\(\tau>0\), on the orthonormal cosine basis.
For any \(\alpha>2\) take
\[
     g(\theta)=\sum_{j\in\mathbb Z} e^{-c|j|^\alpha} e^{ij\theta},
     \qquad p_\pm=(1\pm\delta g)/2 ,
\]
with \(c\) sufficiently large depending on \(\alpha\) and
\(0<\delta<\|g\|_\infty^{-1}\). This is an entire real
likelihood pair. Put
\[
           \beta=3-2/\alpha,\qquad
           H=A^*A,\qquad B=KM_g .
\]

**Theorem HP.** For this one fixed sensor and every \(\tau>0\),
there are \(0<C_1\le C_2<\infty\) such that
\[
      C_1 j^\beta\le -\log\lambda_j(H)\le C_2 j^\beta
                             \qquad(j\ \text{sufficiently large}). \tag{AH1}
\]
In particular any power strictly between two and three occurs
as a full limit of the logarithmic exponent, without changing
the geometry or alphabet. The upper bound on the eigenvalues
holds for any finite tuple whose Fourier coefficients satisfy
\(|\widehat p_i(k)|\le C e^{-c|k|^\alpha}\) with any \(c>0\).

### The path cost lower bound

In the normalized Fourier recurrence of IH §11 a conditional
column at target frequency \(k\) is a sum over paths whose
first \(L\) visited frequencies are \(x_0=k,\ldots,x_{L-1}\).
The path up to the following index \(x_L\) costs at least
\[
             \sum_{i=0}^{L-1}
                 \{\tau |x_i|^2 + c|x_{i+1}-x_i|^\alpha\}.
\]
This uses absolute values of the coefficients and an additional
factor \(C^L\) for the normalizations. The latter are bounded
by the positive minimum of the heat kernel times the
stationary letter masses after removal of absent letters.
Pad short tests by terminal blanks. The remaining normalized
column is a probability density with Fourier coefficients
of modulus at most one. Take
\(L=\lceil |k|^{1-2/\alpha}\rceil\). If the path stays
above \(|k|/2\) in absolute value through the visited indices,
the heat sum is at least \(c'|k|^\beta\). Otherwise the
displacements have sum of absolute values at least \(|k|/2\)
and their cost is at least
\(c L^{1-\alpha}(|k|/2)^\alpha\gtrsim |k|^\beta\).
Use half the action for this bound and the other half to
sum the increments, with loss at most another \(C^L\).
Thus all conditional columns have Fourier coefficients
bounded by \(C e^{-c'|k|^\beta}\). The tail Hilbert–Schmidt
estimate of IH §11 gives the claimed spectral upper bound.
This proof also works on flat tori with the exponent on
\(j\) divided by the dimension.

### A positive minor estimate

Let \(G\) be the matrix of multiplication by \(g\) on the
cosine basis numbered \(0,1,\ldots\). All its entries are
between \(e^{-c|i-j|^\alpha}\) and twice that number, since
the folded summand has frequency \(i+j\) and the constant
row or column uses the usual square-root normalization.
For any two strictly increasing lists \(i_1<\dots<i_m\)
and \(j_1<\dots<j_m\) of nonnegative indices,
\[
  \det G_{I,J}\ge
     2^{-m}\exp\!\left(-c\sum_{k=1}^m |i_k-j_k|^\alpha\right).
                                                                    \tag{AH2}
\]
Here is a direct scaling proof. Write \(a_{kl}=\log G_{i_k j_l}\).
The second differences of \(n\mapsto |n|^\alpha\) on the
integer line are at least two. By summing the unit rectangular
inequalities for the negative cost and allowing the bounded
folding factors,
\[
      a_{kl}+a_{k+1,l+1}-a_{k,l+1}-a_{k+1,l}\ge C_0
\]
with \(C_0\) as large as desired by increasing \(c\).
Scale consecutive columns so in the scaled log matrix
the difference of columns \(l+1,l\) at row \(l\) is the
negative of that at row \(l+1\). These choices recursively
fix the column factors up to a common scalar. The differences
increase by at least \(C_0\) per row. Normalize each row
by its diagonal. Summing column differences from the
diagonal shows the off-diagonal entries are at most
\(\exp(-C_0|k-l|^2/2)\). The operator-norm difference
from the identity is below \(1/2\) by row and column sums
for large \(C_0\). Its determinant is positive by continuous
interpolation and at least \(2^{-m}\) by singular values.
Undo the scaling using the product of the original diagonal
entries. This proves (AH2), and heat row scaling gives the
corresponding strictly positive minors for \(B\).

### A weighted count of paths for a cofactor

For a positive integer \(m\), denote the first \(m\)
cosine coordinate columns by \(E_m\), with row numbers
\(0,\ldots,m-1\), and let \(P_m\) project onto them.
Take positive integers \(h,L\) with \(n=hL\),
\(h\asymp n^{2/\alpha}\). Form the square matrix
\[
       T=P_n[\,E_h,\ B E_h,\ldots,B^{L-1}E_h\,].
\]
Then
\[
                         \|T^{-1}\|\le e^{C n^\beta}.           \tag{AH3}
\]
In particular the inverse costs the order of one long path,
rather than the order of the determinant of all the paths.

For the determinant, first expand on the fresh \(E_h\)
columns, then expand the remaining product with \(B\)
by Cauchy–Binet, and repeat. Every surviving term is
nonnegative by (AH2). Indeed a row set allowing the fresh
columns must begin with all their indices, giving positive
sign for that expansion. The sums can first be taken on
a finite window and then passed to the limit by bounded
operator multiplication and convergence on each column.
One term always takes the lowest possible intermediate
row sets. At stage \(k=1,\ldots,L-1\) it maps
\(0,\ldots,kh-1\) to \(h,\ldots,(k+1)h-1\).
Let
\[
  M_0=\sum_{k=1}^{L-1}kh,\qquad
  \mathcal E_0=
       \sum_{k=1}^{L-1}\tau\sum_{i=h}^{(k+1)h-1}i^2
                             + c h^\alpha M_0 .
\]
The determinant is at least
\(\exp(-\mathcal E_0-M_0\log2)\) by (AH2).

A cofactor omits one terminal row and one injected column.
Expand in the same order, now bounding by absolute values
and expanding every determinant into permutations. There
are \(M_0-O(L)\) edges in each term: the missing column
removes exactly the number of steps in its own life.
Before fresh injection at stage \(k\) the target rows are
distinct, avoid the occupied fresh slots and number either
\(kh\) or \(kh-1\). At most one of the fresh slots can be
missing. Thus the sum of their **capped** heat costs
\(\tau\min(i^2,n^2)\) is at least the corresponding canonical
sum minus \(2\tau n^2\). We keep the remaining
\(\tau(i^2-n^2)_+\) for summation.

For displacements the convex bound
\[
                |z|^\alpha\ge h^\alpha+
                             \alpha h^{\alpha-1}(z-h)
\]
holds even on backward edges. The signed displacements
telescope to the sum of the terminal indices minus the sum
of all injected indices. This differs from \(h M_0\) by at
most \(n+h\), irrespective of the intermediate row sets.
Consequently the total action is at least
\[
 \mathcal E_0-O(L n^2+Lh^\alpha+n h^{\alpha-1})
              +\tau\sum_{\text{target rows}}(i^2-n^2)_+
      \ \ge\ \mathcal E_0-C n^\beta+
                  \tau\sum_{\text{target rows}}(i^2-n^2)_+ .
\]
The final sum permits all intermediate row indices to be
summed independently for an upper bound: each unconstrained
target costs at most
\(\sum_{i\ge0}\exp(-\tau(i^2-n^2)_+)\le C_\tau(1+n)\).
Freshly inserted rows are fixed. The permutation count is
at most \((n!)^L\), and the folded coefficient factors
at most \(2^{M_0}\). Their total logarithmic cost including
the row sums is \(O(nL\log(2+n))=o(n^\beta)\).
This bounds the absolute cofactor by
\(\exp(-\mathcal E_0+C'n^\beta)\). Divide by the determinant
and use the matrix dimension to get (AH3).

### Preparing the seed window with actual words

First, \(P_m A\) onto the first \(m\) cosines always has a
finite-word right inverse: use \(h=1,L=m\) in the positive
determinant argument. The sole seed is the constant \(1\),
and every added \(B\) is an available one-letter step by
(IH3) with contrast \(s/\delta\). This justifies initializing
any finite number of radii and requires no spectral interpolation.

Now fix a large target \(N\), take \(h=\lfloor N^{2/\alpha}\rfloor\),
\(L=\lceil N/h\rceil\), and \(n=hL\).
The matrix in (AH3) covers at least the desired window and
\(n\asymp N\). Let \(m=\lfloor N/2\rfloor>h\).
Given a right inverse \(S_m\) for \(P_m A\) write
\(D_m=\log\max(1,\|S_m\|)\). Prepend \(b\) blanks to prepare
the first \(h\) seeds using
\[
        X=K^b A S_m K^{-b} E_h .
\]
Here \(K^{-b}\) acts only on the finite seed parameter.
The result satisfies
\[
       \|X-E_h\|\le
        \exp\big(D_m-\tau b[m^2-(h-1)^2]\big).
\]
Choose \(b\) the least positive integer making this at most
\(e^{-C_0 N^\beta}\) with \(C_0\) sufficiently large relative
to (AH3). Then
\[
     b\le 1+C(D_m+N^\beta)/N^2 .
\]
Replacing \(E_h\) by \(X\) in the full matrix changes it in
operator norm by at most
\(\sqrt L\max(1,\|B\|)^L e^{-C_0 N^\beta}\),
absorbed by (AH3). Its inverse is bounded by twice that
in (AH3). These are genuine word operations: after the blank
preparation each application of \(B\) on a hidden column is
the single bounded contrast followed by the earlier test.
Extend the target by zeros to dimension \(n\) and invert the
matrix. The new right inverse and its maximal word length
\(l_N\) satisfy
\[
 \begin{split}
    D_N&\le D_m+\tau b(h-1)^2+C_1 N^\beta
          \le (1+C_2 h^2/N^2)D_m+C_3 N^\beta,\\
    l_N&\le l_m+b+L .
 \end{split}
\]
All constants are independent of the earlier inverse.
As \(h/N\to0\) and \(m\le N/2\), the first recurrence gives
\(D_N=O(N^\beta)\). The second then gives
\(l_N=O(N^{\beta-2})\). This proves the lower eigenvalue
bound by min-max and the stated strict Hankel convention.
In fact the matching witnesses have half-record length
\(O(j^{1-2/\alpha})\).

## 2. Exact leading coefficient with two contrasts

There is a sharp version of the interpolation with a third
letter. Keep \(\alpha>2\) and \(c>0\), now arbitrary.
Split the Fourier series of §1 into \(g_0,g_1\) at even
and odd frequencies, respectively. Choose three strictly
positive letter probabilities whose linear span contains
\(1,g_0,g_1\), for example by two sufficiently small centered
contrasts of the uniform law. The following parameters are
in the original circle units:
\[
 \beta=3-2/\alpha,\qquad
 h_*=\left(\frac{\tau}{c(\alpha-1)}\right)^{1/\alpha},\qquad
       \mathcal C=\frac{c\alpha}{\beta}h_*^{\alpha-1}.
\]
**Theorem HC.** At every fixed positive heat time, the
same three-letter sensor has the exact asymptotic
\[
           \lim_{j\to\infty}
            \frac{-\log\lambda_j(H)}{j^\beta}=2\mathcal C.     \tag{AH4}
\]
The even sector has one degree per nonnegative frequency.
The lower bound on this limit inferior applies to any
reflection-symmetric tuple with Fourier decay
\(C e^{-c|j|^\alpha}\), including the binary example of §1.
For a general circle tuple count both signs of the frequencies,
which introduces the factor \(2^{-\beta}\) in that lower bound.

### The optimal propagation cost

For \(F(x)=C x^\beta\), \(x\ge0\), consider
\[
       \rho_i=\max_{m\ge0,\ m\ {\rm integer}}
          \exp\{F(i)-F(m)-\tau i^2-c|i-m|^\alpha\}.
\]
Write \(x_i\) for the real minimizer of
\(G_i(x)=F(x)+c|i-x|^\alpha\), \(x\ge0\).
It lies in \((0,i)\) for \(i>0\), with
\[
 C\beta x_i^{\beta-1}=c\alpha(i-x_i)^{\alpha-1},\qquad
 i-x_i\sim (C\beta/(c\alpha))^{1/(\alpha-1)}i^{2/\alpha}.
\]
Indeed the equation is equivalently \(i=x_i+k x_i^{2/\alpha}\)
with \(k=(C\beta/(c\alpha))^{1/(\alpha-1)}\).
The integer optimum differs in cost from the real one by
\(O(i^{2-4/\alpha}+i^{\beta-2})=o(i^2)\), by rounding
and the second derivative estimate near \(x_i\).
The mean value theorem therefore gives
\[
        \frac{\log\rho_i}{i^2}
           \longrightarrow c(\alpha-1)
                (C\beta/(c\alpha))^{\alpha/(\alpha-1)}-\tau .
                                                                    \tag{AH5}
\]
It vanishes exactly at \(C=\mathcal C\).

For \(C<\mathcal C\) the sum over \(m\) of the displayed
exponentials is \(O(e^{-\eta i^2})\) for some \(\eta>0\).
For \(m\le2i\) use (AH5), and for \(m>2i\) sum the
superquadratic tail directly. On the full Fourier lattice
use evenness of \(F(|m|)\) to dominate by twice this sum.
Each normalized future column has bounded low coefficients
since it is a probability density. In the Fourier recurrence
for one more letter, the supremum of its coefficients in
the weight \(e^{F(|j|)}\) is contracted at every sufficiently
high output degree by the last sum times a fixed constant
accounting for the letter probabilities. Induction from
the empty column gives a uniform weighted supremum bound.
Project outside a frequency window and use the tail estimate
as in §1. Let \(C\uparrow\mathcal C\) to get the asserted
universal side of (AH4).

### A lower frame inequality on the weighted frequency axis

Take \(C>\mathcal C\) and put \(D=\operatorname{diag}(e^{-2F(i)})\)
on the cosine sector. Let \(B_a=KM_{g_a}\), \(a=0,1\).
For every small fixed \(\epsilon>0\) we will show
\[
       D\le C_\epsilon AA^*
               +\epsilon\sum_{a=0}^1 B_a D B_a^*               \tag{AH6}
\]
in positive operator order. The strength of this inequality
is that the factor of \(AA^*\) is finite and the feedback
coefficient \(\epsilon\) can be arbitrarily small.

First consider the row vectors
\[
       T_{i;(a,m)}=e^{F(i)-F(m)}(B_a)_{i,m}.
\]
The entry vanishes unless \(a\equiv i-m\pmod 2\).
In the allowed channel it is between the exponential defining
\(\rho_i\) at \(m\) and twice that value. For all large \(i\)
choose an integer minimizer \(m_i\) of \(G_i\). It satisfies
\(|m_i-x_i|\le0.6\) eventually: the minimizer is one of
the two neighboring integers, and the ratio of the largest
to the smallest second derivative within two of \(x_i\)
tends to one. Compare the cost to that of the nearest
integer using Taylor's theorem. Moreover
\(x_{i+2}-x_i\to2\), by the inverse relation in (AH5).
Consequently the chosen columns
\((a_i,m_i)\), \(a_i\equiv i-m_i\pmod2\), are all distinct
for large \(i\). A column chosen by another row \(j\) is
invisible to row \(i\) unless \(i,j\) have the same parity.
For such \(j\ne i\),
\[
       |m_j-x_i|\ge0.95|j-i|-0.6\ge1.3
\]
after increasing the starting index. On the unit neighborhood
of \(x_i\), the second derivative of \(G_i\) is bounded below
by a number \(b_i\to\infty\), with upper bound at most
\(1.1 b_i\), by \(\alpha>2\). By convexity beyond that
neighborhood and comparison to the cost of a nearest integer,
\[
            G_i(m_j)-G_i(m_i)\ge c_0 b_i |j-i| .
\]
For example use the supporting slope at distance one from
\(x_i\), gaining \(b_i/2+b_i(|m_j-x_i|-1)\) relative
to the minimum, then subtract at most \(1.1b_i/8\).
Thus on the chosen columns, dividing rows by \(\rho_i\)
leaves diagonal at least one, at most two, and an off-diagonal
operator of norm less than \(1/2\) by summable row and column
bounds. For vectors \(f\) supported in sufficiently high
indices \(i\ge m_0\), it follows that
\[
        \sum_a\|D^{1/2}B_a^* f\|^2
                 \ \ge\ \tfrac14\sum_{i\ge m_0}
                                \rho_i^2 e^{-2F(i)}|f_i|^2 .
\]
First use finite-support vectors and then pass by approximation,
retaining only finite partial sums on the right if necessary.
By (AH5) we may take the minimum of \(\rho_i\) there as large
as desired. Splitting off the low part and applying the triangle
inequality consequently gives
\[
       D\le C'_\epsilon P_{m_0}
                    +\tfrac14\epsilon\sum_a B_a D B_a^* .
\]
Here and below \(P_{m_0}\) is also used for its projection
operator onto the low coordinates.

### Low modes and feedback

The low projection in the last inequality can be replaced
by \(C'' AA^*+\eta D\), for any prescribed small \(\eta>0\).
Indeed each coordinate through \(m_0-1\) has a preparation
in the finite span of the columns \(K^j g,\ 1\le j\le m_0\),
exact after low projection, by the Vandermonde matrix of
distinct heat eigenvalues and all nonzero coefficients of
\(g\). Each of these columns is available because
\(g=g_0+g_1\). Its \(D^{-1/2}\) norm is finite since
\(\alpha>\beta\). For a preparation of coordinate \(i<m_0\),
prepend \(b\) blanks and multiply by \(e^{b\tau i^2}\).
The low projection is unchanged and the weighted high error
tends to zero by the strict spectral gap. Thus for a finite
column operator \(X=AT\) one has
\(\|D^{-1/2}(X-E_{m_0})\|\le\sqrt{\eta/2}\).
Taking adjoints and squaring the triangle inequality gives
\(P_{m_0}\le 2\|T\|^2 AA^*+\eta D\).
Absorb the last term with sufficiently small \(\eta\) in
the preceding inequality to prove (AH6).

For \(\mathcal B(X)=\sum_a B_a X B_a^*\), (IH3) gives
\(\mathcal B(AA^*)\le C_* AA^*\) since each contrast is a
bounded letter test. Choose \(\epsilon>0\) with
\(\epsilon C_*<1\) and \(\epsilon\|\mathcal B\|<1\).
Iterating (AH6) gives
\[
     D\le C_\epsilon\sum_{i=0}^{n-1}
                 (\epsilon C_*)^i AA^*
                +\epsilon^n\mathcal B^n(D).
\]
Let \(n\to\infty\) to obtain \(D\le C''' AA^*\).
Min-max and then \(C\downarrow\mathcal C\) prove (AH4).
No inverse unbounded diagonal operator acts on a random
observation. All the comparisons in positive order are
between bounded operators.

The argument did not require the frequency \(j\) to be
read separately. The two available nonconstant observations
select the parity of the displacement, which separates
colliding integer minimizers of the one-step action.
Higher-dimensional products of independent copies with a
product alphabet give further exact powers. In particular,
on a product of \(d\) such circles with powers
\(\beta_i\in(2,3)\), independence gives
\(H=\bigotimes_i H_i\) after grouping the alphabet by coordinates.
Write \(a_i=2\mathcal C_i\) and \(b=\sum_i 1/\beta_i\).
Then
\[
 \#\{j:\lambda_j(H)\ge e^{-u}\}
 \sim u^b\,
      \frac{\prod_i \Gamma(1+1/\beta_i)a_i^{-1/\beta_i}}
                          {\Gamma(1+b)} .                       \tag{AH7}
\]
Indeed count the nonnegative orthant lattice points in
\(\sum_i a_i x_i^{\beta_i}\le u\) by Riemann sums; the
boundary has zero volume and finitely many exceptional
indices in any one factor have lower order. Substitution
in the simplex integral gives the constant.
This supplies every intermediate exponent between
\(2/d\) and \(3/d\) in the reciprocal spectral count, in
particular in dimension four.

## 3. The optimal coefficient already with a binary entire sensor

One can avoid the second contrast by using a sequence of
available displacements with growing gaps but asymptotically
unit ratio. This also gives a sharp result as a function of
the decay of the individual Fourier coefficients.

Fix \(\alpha>2,\ c>0\) and choose an integer
\[
                   p>\max(1,2/(\alpha-2)).
\]
Let \(\mathcal S=\{m^p:m=1,2,\ldots\}\) and take
\[
    g(\theta)=\sum_{j\in\mathcal S}
           e^{-c j^\alpha}(e^{ij\theta}+e^{-ij\theta}),\qquad
            p_\pm=(1\pm\delta g)/2,\qquad
                 0<\delta<1/\|g\|_\infty .
\]

**Theorem HB.** This one binary entire sensor satisfies the
exact coefficient (AH4) at every fixed positive heat time.
The exponent and coefficient use the same
\(\beta,\mathcal C\) as in §2. Together with the universal
side of that section this attains the least possible leading
cost for the indicated reflection-symmetric decay envelope.
The proof uses one extra blank inside a long fixed word to
eliminate the competing displacements at a transition.
The extra word length is fixed before the frequency tends to
infinity and may depend on the slack in the coefficient.

### The choice at a transition

Use \(C>\mathcal C\), \(F(x)=C|x|^\beta\) for real \(x\),
and \(D\) as in §2. Put \(B=KM_g\) in this section.
At a high target degree \(i\) use the price
\[
      a_i(z)=F'(i)z-c|z|^\alpha .
\]
Its real maximizer is \(s_i=k i^{2/\alpha}\) with
\(k=(C\beta/(c\alpha))^{1/(\alpha-1)}\).
Let \(h\le s_i<H\) be consecutive members of \(\mathcal S\)
and put \(d=H-h\) locally. Then
\[
 h\sim H\sim s_i,\quad d\asymp h^{1-1/p},\quad
 d=o(h),\qquad h^{\alpha-2}d/i\longrightarrow\infty .           \tag{AH8}
\]
The last follows from \(i\asymp h^{\alpha/2}\) and the
strict inequality on \(p\). The two outer neighboring gaps
are also comparable to \(d\). Both prices \(a_i(h),a_i(H)\)
exceed \((\tau+\eta)i^2\) eventually for some \(\eta>0\)
by the same calculation as (AH5).
Fix a large integer \(L\) with \(L\eta>4\tau+1\).

Use the column from a starting frequency \(m\) through
\(L\) steps of \(B\). Each step adds some signed displacement
from \(\mathcal S\cup(-\mathcal S)\) and then pays heat.
Number positions by their distance \(r=1,\ldots,L\) from
the end, including their own step, so \(r=L\) is first.
Put
\[
      t_i=\frac{a_i(H)-a_i(h)}{2\tau i d},\qquad
      l=\min(L,\max(0,\lfloor t_i+1/2\rfloor)).
\]
As reference path choose \(h\) for \(r>l\), \(H\) for
\(r\le l\), starting at
\(m=i-Lh-ld>0\). It ends at \(i\). At a position \(r\ne l\),
changing the chosen displacement to the other one loses
at least \(\tau i d\) in the linearized score
\(a_i(z)-2\tau i r z\). The same holds at all positions
when \(l=0\). At \(r=l\ge1\), deleting the long displacement
can instead gain up to \(\tau i d\).
For \(l\ge1\) use the **difference of two available columns**
\[
       B^L e_m-
          e^{\tau b^2} B^{l-1} K B^{L-l+1} e_m,\qquad
                   b=m+(L-l+1)h .                             \tag{AH9}
\]
For \(l=0\) use only the first column. In (AH9), if the
frequency reached just after the step \(r=l\) is \(y\),
the path multiplier is
\(1-\exp(-\tau(y^2-b^2))\).
It deletes all paths using nothing but \(h\) through this
step. On the reference path the multiplier is
\(1-e^{-\tau(2bd+d^2)}\), tending to one.
On every path using only \(h,H\) the multiplier is between
zero and one.

### Comparison with every other path

Work on the integer lattice and then fold to the cosine
sector. A path with displacements \(z_r\) has frequencies
\(y_r=m+\sum_{s=r}^L z_s\). Before the multiplier in (AH9),
the log modulus of the path in the weighted matrix
\(D^{-1/2} B^L D^{1/2}\) equals
\[
       \mathcal E(z)= F(y_1)-F(m)
                     -\tau\sum_r y_r^2-c\sum_r |z_r|^\alpha .
\]
The starting cosine is the normalized sum of the two
opposite characters. By reflection it suffices to evaluate
the start \(+m\) and fold the terminal index by absolute
value, with a bounded constant at zero. The reference
contributes once with unit normalization at the positive
degree \(i\). Write \(z_r^0\) for the reference displacements
and \(u_r=z_r-z_r^0\). The reference score obeys
\[
   \mathcal E(z^0)=\sum_r(a_i(z_r^0)-\tau i^2)+o(i^2)
                          \ge L\eta i^2+o(i^2),
\]
since \(L\) is fixed and
\(i^{\beta-2}h^2+ih=o(i^2)\).
Taylor expansion of the endpoint weight about \(i\), and
dropping the nonpositive quadratic heat differences, give
\[
 \begin{split}
 \mathcal E(z)-\mathcal E(z^0)
   &\le \sum_r\big(a_i(z_r)-a_i(z_r^0)-2\tau i r u_r\big)\\
   &\quad+C_L\sum_r
       \big(h|u_r|+i^{\beta-2}|u_r|^2+|u_r|^\beta\big).
 \end{split}                                                     \tag{AH10}
\]
This bound includes displacements so large that the endpoint
crosses zero, using
\(|F''(x)|\le C'(i^{\beta-2}+|x-i|^{\beta-2})\).

For paths using only \(h,H\) the entire error line is \(o(id)\)
by (AH8) and \(i^{\beta-2}\asymp i/h\).
A nonreference path surviving (AH9) loses at least
\(\tau i d\) in the first line. Indeed if the chosen \(H\)
at \(r=l\) is omitted, the multiplier requires at least
one earlier \(H\) with \(r'>l\). These two changes together
lose exactly \(2\tau i d(r'-l)\) in that line.
All remaining changes cost at least \(\tau i d\) individually.
If the chosen \(H\) is retained, or \(l=0\), all changes
already have that individual bound.

For any other allowed displacement \(z\notin\{h,H\}\),
write \(u=z-z_r^0\). At that site the price alone loses
\[
            a_i(z_r^0)-a_i(z)
                   \ge c_0(h^{\alpha-2}|u|^2+|u|^\alpha).
                                                                  \tag{AH11}
\]
To verify this, a reference choice costs at most \(2\tau i d L\)
relative to the larger of the two prices: a smaller choice
on the low-price side is used only at a transition with
\(|t_i|\le L\). Beyond the neighboring pair, the nearest
side \(h\) or \(H\) is at least a fixed fraction of \(d\)
from \(z\). On \([h/2,2H]\) the price has second derivative
at most \(-c' h^{\alpha-2}\) and drops away from its
optimum. This gives the bound there up to a constant,
since \(|u|\) is comparable to the distance from the nearer
side. Outside that interval, rescaling by \(s_i\) in the
strictly concave function \(a_i\) gives a drop at least
\(c''(h^\alpha+|z|^\alpha)\). In both cases (AH8) absorbs
the transition allowance \(O_L(i d)\).

For a path with such exceptional displacements the multiplier
in (AH9) has absolute value at most
\[
       2\exp\!\left(C_L i\sum_{r:\,z_r\notin\{h,H\}}|u_r|\right).
\]
Indeed \(b^2-y_l^2\le2b|b-y_l|\), and the \(O_L(d)\)
possible difference from all ordinary displacements is
absorbed by a single exceptional one. For \(|u|\gtrsim d\),
the right-hand cost of (AH11) dominates \(i|u|\) by an
unbounded factor. It also dominates the second line in
(AH10) by an unbounded factor, using (AH8), \(h=o(i)\),
and \(\beta<\alpha\). The ordinary positions can gain at
most \(O_L(id)\) in all, again absorbed. Hence the absolute
sum of all nonreference paths, with their multipliers,
divided by the reference magnitude is \(O(e^{-c' i d})\).
For the infinite sum over exceptional steps use, for example,
half of the remaining (AH11) bound for summing
\(\sum_{u\in\mathbb Z}\exp(-c_1|u|^\alpha)\), and the other
half for the uniform exponential saving. This proof requires
neither exact triangularity nor a sign restriction on
those multipliers.

### Closing the weighted operator inequality

Write \(\mathcal W\) for the finite family of operators
in (AH9), including \(B^L\) and every possible location of
its extra blank. For each high degree \(i\), the corresponding
linear combination of columns
\(D^{-1/2} U D^{1/2} e_m,\ U\in\mathcal W\),
after division by its reference amplitude, differs from
\(e_i\) in norm by \(O(e^{-c'i d})\). The coefficients
of this combination have norm at most \(e^{-c''i^2}\)
since the external multiplier costs \(e^{\tau b^2}\le
e^{\tau i^2}\), dominated by the reference amplitude.
These estimates hold for all sufficiently large \(i\)
with the fixed slack \(C-\mathcal C\).

Take \(f\) supported on indices \(i\ge i_0\) and pair each
of these columns with \(D^{1/2}f\). Squaring and summing
the errors costs at most \(o_{i_0}(1)\|D^{1/2}f\|^2\).
The squared main terms sum to at most
\[
    C_L\sum_{i\ge i_0}e^{-2c''i^2}
                   \sum_{U\in\mathcal W}\|D^{1/2}U^* f\|^2 .
\]
This deliberately allows different degrees to use the same
column. Absorption and then splitting off the low part give,
with arbitrarily small coefficient on the sum,
\[
       D\le C_{i_0} P_{i_0}
                   +\epsilon\sum_{U\in\mathcal W} U D U^* .
\]

To handle the low part, the primitive frequency \(1\)
is present, and the reached sector is the whole even sector
by IH §12. Choose finitely many word columns whose projection
onto \(P_{i_0}\) spans that window. Every finite word has
finite \(D^{-1/2}\) norm: any fixed number of convolutions of
sequences bounded by \(C e^{-c|j|^\alpha}\) has the same
power of decay with a possibly smaller positive coefficient,
by splitting the cost equally between the final displacement
and summation of the paths. The added heat factors are
contractions on the Fourier coefficients. Thus the same
blank correction as in §2 applies. Each \(U\in\mathcal W\)
is a true finite word with bounded observation-side operator
by (IH3). The feedback iteration after (AH6) proves
\(D\le C'AA^*\). Taking \(C\downarrow\mathcal C\) and using
the universal estimate of (AH5) proves HB.
The cutoff \(i_0\), the length \(L\), and the comparison
constant need not stay bounded as the slack vanishes.

## 4. A rational tail necessarily pays an extra logarithm

In the primitive circle coordinate assume **all** nonconstant
letters have rational positive-frequency generating series.
Let \(b=1\) or \(2\) denote the reflection or full sector
as in IH §12, and let \(q\ge2\) be the dimension of the linear
span of the likelihood tuple, including the unit.
With \(\tau'\) the primitive heat time,
\[
      \liminf_{j\to\infty}
        \frac{-\log\lambda_j(H)}{j^2\log j}
                    \ \ge\ \frac{2\tau'}{b^2\log q}.            \tag{AH12}
\]
An infinite rational tail therefore cannot achieve any finite
coefficient at the heat power. This applies even to likelihoods
analytic only on a small fixed strip. In conjunction with
(IH29) it bounds the infinite rational case between
\(c j^2\log j\) and \(C j^{7/3}\) in negative log cost.
No equality of these two orders is asserted.

Use the projection \(P_M\) onto degrees through \(M\) in
that sector and \(Q_M=1-P_M\). The one-letter cross space
\[
       \mathcal V_M=\sum_a\operatorname{ran}
                         (Q_M K M_{p_a}P_M)
\]
has dimension at most \(C\) independently of \(M\).
Indeed the positive side of each column beyond the cut is
a shifted exponential polynomial plus a fixed number of
possible initial unit vectors, by partial fractions exactly
as in IH §13. Use conjugacy on the other side or add the
folded cosine term. Heat cannot increase rank.

Consider the common subspace generated by \(\mathcal V_M\)
and its images under words of fewer than \(L\) operators
\(Q_M K M_{p_a} Q_M\). Include the low subspace \(P_M\).
Its dimension is at most \(bM+1+C' q^L\). For a normalized
finite future column, iterate its recurrence \(L\) times
on the high part, padding by blanks at the right if needed.
At every step the emitted low-to-high term lies in
\(\mathcal V_M\); thus all contributions with a crossing in
these \(L\) steps are in the counted subspace. The only
unaccounted term propagated through the high sector every
time, so its norm is at most
\[
                       C_0(C_1e^{-\tau'(M+1)^2})^L .
\]
Here the parent-word normalizers are bounded below by a
fixed positive number as in (IH11), and all conditional
hidden densities have uniformly bounded \(L^2\) norm by
heat smoothing. In the formula of IH §11 for \(AA^*\),
the trace residual of an orthogonal projection is the mean
squared norm of the corresponding lost columns. The same
bound squared therefore controls the eigenvalue after the
counted subspace. Choose
\[
       L=\left\lfloor\log_q(j/(\log j)^2)\right\rfloor,\qquad
       M=\left\lfloor (j-C' q^L-2)/b\right\rfloor
\]
to obtain (AH12).

### A quantitative version for nearly finite crossing rank

The same proof works if the operators \(Q_M K M_{p_a}P_M\)
can be approximated in operator norm with error \(\delta_M\)
by operators with combined range of dimension \(r_M\).
The dimension becomes \(bM+1+C r_M q^L\), and the
unaccounted norm is bounded by
\[
          C_0(C_1e^{-\tau'(M+1)^2})^L+C_2\delta_M .
\]
Indeed earlier errors are propagated only through high
steps, forming a geometric series of ratio at most \(1/2\)
for large \(M\). The spanning bound uses the **actual**
high-to-high steps. Thus if \(r_M\le M^{\theta+o(1)}\)
for \(\theta<1\), and
\(-\log\delta_M/(M^2\log M)\to\infty\), (AH12) holds with
its right side multiplied by \(1-\theta\). To see this,
fix \(\eta>0\), take \(M\) just below
\((1-\eta)j/b\), and \(L=\lfloor(1-\theta-\eta)\log_q j\rfloor\),
then let \(\eta\downarrow0\).
This condition addresses all letters together. A single
rational letter in a richer tuple suffices for the constructive
bound (IH29), but not for this crossing-rank obstruction.

## 5. Checks on the original circle argument, including rational tails

I found no loss of validity in the rational-tail construction in
IH §§12–13. The \(O(j^{5/2})\) sentence introducing that case in
§12 is weaker than the \(O(j^{7/3})\) bound (IH29) actually proved.
Here are the sensitive checks.

* **Reached sector.** The range closure of \(A\) is invariant
  under \(K\) and \(K M_g\), so its orthogonal projection commutes
  with \(K\). The component in its complement of \(K M_g\)
  on the range vanishes. Injectivity of \(K\) then gives invariance
  under \(M_g\), which is self-adjoint for each real letter.
  Thus the projection has the asserted commutant property.
  The two diagonal sequences in its distribution kernel have
  bounded coefficients. On a rectangle where two mark ranges are
  disjoint a continuous function of the tuple separates them,
  so the kernel restricts to zero. Local differentiation in
  \(x-y,x+y\) is legitimate for distributions. After dividing
  out the periods each of the resulting one-variable distributions
  is constant off at most one point. A distribution supported
  at a point is a finite sum of delta derivatives; bounded
  Fourier coefficients allow only the delta itself. If there
  is a common reflection, all finite word columns are even
  after centering, forcing precisely the even projection.
  This establishes the sector used in both parts of (IH27).

* **Crossing span.** For rational positive coefficients, unit-circle
  poles are excluded by taking the top polynomial power in
  the partial fractions and the Cesàro mean square of the
  remaining distinct phases. The largest discrepancy from the
  two-sided extension \(P(j)\) exists, since \(P(-j)\) cannot
  tend to zero. Removing a sole last discrepancy at index zero
  by a scalar subtraction has no effect on the crossing.
  On the conjugate side conjugate the subtraction. The shifts
  \(P(j+l)\) for \(l\ge h_0\) span all the root-polynomial
  vectors, since shift is invertible on each nonzero-root
  block and \(P\) is cyclic there by its highest-degree term.
  The first \(h_0\) discrepancies, in reverse order, then have
  triangular pivots at \(e_{h_0}\). Distant folded terms or
  opposite-side columns belong to the same finite spans and
  their norms tend to zero. This proves exact surjectivity
  onto the desired finite span after a uniformly bounded
  finite-dimensional correction.

* **The high operation.** The formal matrix \(E_{jk}=e_{j-k}\)
  need not itself be bounded. Its combination \(ED\) is bounded
  because the \(k\)-th column has at most \(k+h_0\) entries
  of size \(O(e^{C k}D_k)\). The difference of the actual
  multiplication on \(Dw\) from this discrepancy term is in the
  fixed crossing span by the exponential-polynomial expansion,
  including all folded and conjugate terms. Multiplying that
  difference by \(D\) is a fresh initial crossing correction,
  whose coefficients are bounded by \(C\|w\|\). In particular
  \(DE\) need only be applied on inputs of the indicated
  form; no unbounded operation on an observed word is inferred.

* **The sign of the leading shift.** At upper frequency \(j\)
  the first allowed input is \(j-n_0\). Subsequent inputs
  have the accumulated nonnegative delays in (IH31). This
  works also when \(n_0<0\), in which case the inputs are
  strictly higher. The row-dependent factor after extracting
  \(\lambda^j D_j^n\) is \(e^{2\tau' n_0 m j}\), since
  \(\log(D_{j-i n_0}/D_j)=
    2\tau'(M+j)i n_0-\tau'i^2 n_0^2\).
  The common bound \(|e_{n_0-d}/e_{n_0}|\le C^d\)
  and the heat cost of at least \(e^{-2\tau'Md}\)
  per new delay give the relative error by geometric
  summation. The starting root divided by its leading
  value has modulus at most one on all the delayed paths.

* **Determinant and inverse.** The within-group determinant
  divided by its sorted diagonal product has modulus
  \(\prod_{a=1}^{s-1}(1-e^{-2\tau'|n_0|a})^{s-a}\);
  its log cost is at most linear in \(s\).
  Sorting an inversion between different \(n\)'s gains
  at least \(2\tau'M-O(r^2)\), and within one \(n\)
  at least \(2\tau'|n_0|\). Reserve half the former gain
  at one mixed inversion. The sum of remaining relative
  absolute sizes is bounded by
  \((1-e^{-c})^{-H}\) from the inversion generating
  function. Thus \(H\le c_* M\) with small enough fixed
  \(c_*\) absorbs both the mixed permutations and the
  entrywise errors. A cofactor can be completed to a
  permutation by one entry of leading size at least
  \(e^{-C r M^2}\). This is why the inverse costs
  \(O(rM^2)\) in log norm, not the sum of the diagonal
  log costs. The initial triangular block for positive
  \(h_0\) adds \(O(M r^3+r^4)\), within the same bound.

* **No inaccessible truncation.** In (IH35) the subtraction
  uses the deterministic low vector \(P_M G w\) of an already
  identified column. Since \(P_M X=I\), the subtraction
  cancels the low projection exactly, and the normalized heat
  on the remaining coordinates has norm at most one. On
  high inputs the blank operation is exactly \(D\).
  The coefficient corrections use the ideal vectors in one
  linear combination of the prepared crossings. Each branch
  of the resulting expansion pays for the previous preparation
  just once. The terminal inverse estimate and the hidden norm
  bound in (IH33) are independent of the extra blank count
  \(C_2 R^{1/3}\). This permits choosing that count after
  setting the hidden-error tolerance and closes both norm
  recurrences without a circular initialization.

The sharp circle witness (IH15)–(IH18) uses ordered disjoint
moment intervals in \((0,1)\). The change \(x\mapsto x+x^{-1}\)
is strictly decreasing there, so no determinant sign is lost
on antisymmetrization. The cofactor column basis changes to
cosine polynomials or, after division by \(x^{-1}-x\),
the corresponding sine quotient polynomials. Their polynomial
coefficient bounds cost \(e^{O(R)}\) by evaluation on
\([-2,2]\) and trigonometric orthogonality. The comparison of
the two group integrals has only a linear log cost by Jensen
in the added variable. Thus overshooting by a fixed number of
degrees leaves the required tail error at a single heat tick.
The division by two in passing from \(\lambda_j(H)\) to the
cost of \(A\), and the factor two in counting the full-circle
frequency labels, give the coefficient of (IH14).
These checks address the deterministic circle arguments.
I have not independently audited the simultaneous random
probe estimates on arbitrary flat forms in IH §9.

## 6. Arbitrarily slow loss of the cubic coefficient, with a full equivalent

At the other edge of the intermediate family the near-cubic
cost has a particularly simple description. Let
\(b_j>0,\ j\ge1\), increase strictly to infinity, and assume
the increments \(d_j=b_{j+1}-b_j\) satisfy
\(d_{j+1}\ge(1+\eta)d_j\) eventually for some fixed \(\eta>0\).
Put
\[
                m(u)=\max\{j:b_j\le u^2\}
\]
for large \(u\). The same circle with
\[
        g(\theta)=2\sum_{j\ge1}e^{-b_j}\cos(j\theta),\qquad
                     p_\pm=(1\pm\delta g)/2
\]
and sufficiently small positive \(\delta\) has
\[
        \boxed{\displaystyle
        -\log\lambda_j(H)\sim\frac{2\tau\,j^3}{3m(j)} .}        \tag{AH13}
\]
This holds for every fixed \(\tau>0\). The series is entire.
In particular \(b_j=e^{a j}\) gives
\(-\log\lambda_j(H)\sim (a\tau/3)j^3/\log j\).
The coefficients may fall much faster, with arbitrarily large
jumps. For any prescribed \(g_0(j)\to\infty\) one can impose
\(\sqrt{b_k}\) so large that \(g_0(j)\ge k^2\) for every
integer \(j\ge\sqrt{b_k}\), and enforce the increment
condition inductively. Then \(g_0(j)(-\log\lambda_j)/j^3\)
tends to infinity along **all** indices, although the
coefficient normalized just by \(j^3\) tends to zero.
This is an individual asymptotic construction, separate
from the residual limsup assertion (IH37).

### The appropriate weight

For \(a>0\) choose
\[
      G_a(x)=\min_{j\ge1}\frac{a x^2+b_j}{j},
        \qquad F(x)=\int_0^{|x|}G_a(s)\,ds .
\]
Then
\[
  G_a(x)\sim a x^2/m(x),\quad
  F(x)\sim a |x|^3/(3m(|x|)),\qquad
      \max_{j\ge1}\{jG_a(x)-b_j\}=a x^2.                        \tag{AH14}
\]
To check this, \(b_j\) has at least geometric growth
eventually since \(b_j\le C d_{j-1}\) there.
Consequently \(m(x)=O(\log x)\) and \(m(c x)=m(x)+O_c(1)\)
for every fixed positive \(c\). Choosing \(j=m(x)-
\lfloor\sqrt{m(x)}\rfloor\) gives the required upper bound
for \(G_a\). No minimizing index can exceed \(m(x)+O_a(1)\):
beyond that point \(b_j/j\) increases geometrically from
a value bounded below by \(c x^2/m(x)\).
The lower bound follows, and every minimizing index is
asymptotic to \(m(x)\). The last equality is exact.
For the integral use \(G_a(tx)/G_a(x)\to t^2\) at
\(0<t\le1\) and monotonicity. Also \(G_a\) is locally
Lipschitz with Lipschitz constant \(O(x/m(x))\) on
\([x/2,2x]\), by the displayed minimizing functions and
their allowable indices there.

For \(a<\tau\), convexity gives
\(F(i)-F(j)\le G_a(i)(i-j)\) for \(i,j\ge0\).
Thus all entries of the weighted one-step recurrence
have exponential factor at most \(e^{-(\tau-a)i^2}\)
before bounded constants, by (AH14). For indices \(j>2i\)
also use monotonicity of \(F\) and summability of the
Fourier coefficients, so the row sum has exponential decay.
This proves the lower bound on negative log eigenvalues by
the same induction as in §2. The frequency tail can be
summed since \(F(i+1)-F(i)\to\infty\).

### Matching transfer with one marker

Take \(a>\tau\). At row \(i\) the price is now
\(P(z)=G_a(i)z-b_{|z|}\) for signed nonzero jumps.
Choose a maximizing positive jump and its **better** immediate
neighbor, denoting the two by \(h<H=h+1\).
For large \(i\) these indices tend to infinity, and both
are asymptotic to \(m(i)\). Their prices are at least
\(a i^2-G_a(i)\), since the loss to the lower neighbor
is at most \(G_a(i)\). All other jumps lose at least
\(c_0 G_a(i)\) per unit of distance from this pair, relative
to the maximum. Indeed at the maximizing jump \(j\),
\(d_{j-1}\le G_a(i)\le d_j\). The larger of the two adjacent
losses is at least a fixed multiple of \(G_a(i)\) by the
increment ratio. After another step on either side each
further loss is at least a fixed multiple of \(G_a(i)\).
Finitely many early increments do not affect this argument.
Negative jumps have negative linear term and obey the same bound.

Use exactly (AH9) with \(d=1\),
\(t_i=(P(H)-P(h))/(2\tau i)\), and a fixed \(L\)
large compared to \(\tau/(a-\tau)\).
The reference score is \(L(a-\tau)i^2+o(i^2)\)
since all reference positions are within \(O_L(m(i))\)
of \(i\), and the linearization error of \(F\) there is
\(O_L(i m(i))\). For a path with each \(|u_r|\le4m(i)\),
the error term in (AH10) is now
\[
       O_L\left(\sum_r m(i)|u_r|
                          +\frac{i}{m(i)}\sum_r |u_r|^2\right).
\]
For ordinary jumps \(|u_r|\le1\) this is \(o(i)\) in total.
For exceptional jumps it and all linearized heat changes
are \(O_L(i\sum|u_r|)\), negligible compared to the price
loss because \(G_a(i)/i\to\infty\). The reference jump
has a loss from the maximum of at most \(O_L(i)\)
whenever the smaller-priced value is used, by the rule
selecting \(l\) in (AH9). This proves the same exponential
suppression for these paths, including the filter multiplier.

For larger deviations put \(Z=\max_r|z_r|\); then \(Z\ge
(3-o(1))m(i)\). The corresponding price loss can be bounded
directly using \(b_Z\). Since \(b_{m(i)+1}>i^2\) and the
\(b_j\) increase geometrically thereafter,
\(b_Z/(i^2+Z^3)\to\infty\) uniformly in this range.
The possible growth of the endpoint \(F\) over its starting
value is \(O_L(i^2 Z+Z^3)\) by \(G_a(s)\le C(1+s^2)\);
this too is \(o(b_Z)\), by the same geometric growth.
The filter costs \(O(i^2)\) in the logarithm. Thus paths
with such a jump are bounded relative to the reference by
\(e^{-b_Z/2}\) for large \(i\), absorbing even a polynomial
number \(O_L((1+Z)^L)\) at each \(Z\).
All other surviving nonreference paths using only the two
ordinary jumps lose at least \(\tau i\) before the
\(o(i)\) errors, by the two-position cancellation in §3.

The normalized columns therefore differ from the coordinate
vectors by \(O(e^{-c'i})\) in norm, and the required
coefficients are bounded by \(e^{-c''i^2}\).
The low-sector argument is simpler here: all Fourier
coefficients at positive frequencies are present, and decay
faster than \(e^{-C i^3}\) for any fixed \(C\).
The initial finite Vandermonde preparations and blank correction
of §2 apply directly. The feedback argument proves
\(D\le C' AA^*\) for \(D_{ii}=e^{-2F(i)}\).
Use (AH14) and decrease \(a\) to \(\tau\) to finish (AH13).

## 7. One fixed binary law defeats every bounded observation order

The disappearance of a reflection can change the **asymptotic
coefficient** of the full predictive spectrum while leaving
arbitrarily high prescribed finite orders of the observations
unchanged. Even knowing every possible time gap at these orders
does not help.

**Theorem HU.** Fix \(\alpha>2\), \(c>0\). On the ordinary
circle with any fixed heat tick there is a **single fixed**
strictly positive binary entire sensor \(p^0\) such that for
each integer \(k\) there is another \(p^{(k)}\) on the very
same smooth circle with all the following properties.

1. The two letter laws agree for every choice of at most
   \(k\) observation positions, at **all** time spacings.
   Even arbitrary finite hidden heat trees with at most \(k\)
   individual letter emissions give the same distributions.
   The degree and total length of unobserved parts of the
   tree need not be bounded.
2. The full ordinary word laws differ. The strict Hankel
   eigenvalues at every positive tick satisfy, with the
   \(\mathcal C,\beta\) of §2 for that tick,
   \[
      -\log\lambda_j(H^0)\sim2\mathcal C j^\beta,\qquad
      -\log\lambda_j(H^{(k)})\sim
                        2\mathcal C\,2^{-\beta} j^\beta.        \tag{AH15}
   \]
   The alternative sensors can tend to \(p^0\) uniformly
   on compact complex strips, and have the **same Fourier
   support and the same individual coefficient magnitudes**.
3. The reached spaces are respectively the reflection-even
   sector and full circle \(L^2\). Thus a full-sector test
   and the high-precision coefficient both require unbounded
   observation order at this one benchmark law.

The count in this assertion is of individual observations.
It does not restrict a branch carrying an unbounded word
record to cost only one. All statement-1 equalities are exact
at every chosen \(k\).

### A frequency sequence with two seemingly opposite properties

Begin with the frequency 1. For all sufficiently large
integers \(m\), select one positive odd integer \(h_m\)
in
\[
       [\,e^{\sqrt m},\
              e^{\sqrt m}(1+1/(20\sqrt m))\,].
\]
Require that no integer relation among 1 and the frequencies
selected through \(h_m\) have a nonzero coefficient at
\(h_m\) and sum of absolute coefficients at most
\[
         L_m=\left\lfloor
                 \frac{\sqrt m}{(\log m)/2+3\log\log m}\right\rfloor.
\]
This is possible inductively. Encode such a relation by a
multiset of at most \(L_m\) signed occurrences of the available
frequencies. Each multiset with nonzero total coefficient at
the unknown integer excludes at most one choice.
There are at most \(\binom{2m+4+L_m}{L_m}\) such multisets.
Their log count is at most
\(L_m((\log m)/2+\log\log m+O(1))\), below
\(\sqrt m-\log m\) eventually. There are therefore more
available odd integers than exclusions. The interval lengths
also ensure
\[
     h_{m+1}-h_m\asymp h_m/\log h_m,\qquad
     h_{m+1}/h_m\to1.
\]
Thus these sparse frequencies are asymptotically dense
in **ratio** while their relation lengths diverge.
Write \(\mathcal S\) for the resulting support including 1.

Take the sensor of HB on this support. For given \(k\)
choose a large \(m\) with \(L_j\ge k\) for every \(j\ge m\).
Multiply only the Fourier coefficient at \(h_m\) by \(i\)
and its negative counterpart by \(-i\). Choose the common
positive contrast factor small enough to ensure strict
positivity for all choices by absolute summation. Reality,
entire analyticity and the stated convergence follow
immediately. Every zero-sum list of at most \(k\) frequencies
has equal counts of \(+h_m\) and \(-h_m\). Indeed otherwise
the largest frequency with nonzero net coefficient contradicts
the construction.

Expand the finite observation product on a tree in Fourier
series. Simultaneous translation of all hidden angles leaves
its law unchanged, so only zero total frequency contributes.
On every such term the two phase factors cancel. This proves
item 1, including the blank terms of the letter products.
Conversely take \(h_m+1\) copies of the signed contrast along
an ordinary word. At the original sensor every zero-total
term has nonnegative weight: the Fourier coefficients are
positive and the intervening heat factors are strictly
positive real exponentials of squared running frequencies.
At the new sensor the real part of each term can only
decrease. The term with one \(+h_m\) and \(h_m\) occurrences
of \(-1\) decreases strictly. Thus even an ordinary unit-step
record distinguishes the two sensors at a finite larger
order.

### Why the coefficient changes

All the hypotheses on spacing used in the proof of HB hold:
\(d\asymp h/\log h\) for the two neighboring high jumps there,
the adjacent outer gaps are comparable, and
\[
            h^{\alpha-2}d/i
                   \asymp h^{\alpha/2-1}/\log h\to\infty .
\]
All the estimates from (AH8) onward apply to this choice.
In the original sensor the support is primitive with reflection
center zero, and IH §12 gives the full even reached sector.
For the perturbed sensor a reflection must preserve its first
harmonic, so on the circle its center parameter is again zero.
That would reverse the modified sine, which is impossible.
The reached sector is now the entire circle space by the
same commutant proof.

For completeness HB works on the perturbed sensor in the
**full** Fourier basis. Use the start \(+m\) in (AH9)
for the target \(+i\), and the reflected construction for
the target \(-i\). There is no folding. The path weight
bounds used absolute values, and the reference jumps are
eventually beyond the single modified frequency. Even a
nontrivial phase on a reference column could be removed by
scalar multiplication because the filter killed competing
paths before using any information about their phase.
The rows over the negative indices are included in the
error sums of (AH10)–(AH11), which already allowed paths
crossing zero. There are only twice as many targets in the
summable column errors. The low part now uses the dense
full reached space, with the same superquadratic tail for
every finite preparation. The positive-order comparison
holds with diagonal \(e^{-2F(j)}\) on \(j\in\mathbb Z\).
Counting both signs and using the full-lattice envelope
gives the second coefficient of (AH15). This proves HU.

### A four-dimensional version

Take the product of four of the fixed circles, with the
product of the four binary likelihoods as a single
sixteen-letter alphabet. In one factor only, make the
chosen phase change. Independence gives all the same
tree equalities at order \(k\), and taking marginals gives
a distinguishing higher word. The count
\(\#\{j:\lambda_j(H)\ge e^{-u}\}\) has the form (AH7) with
power \(4/\beta\). Its leading coefficient is precisely doubled
by the phase change in that one factor. The flat
four-dimensional heat step and stationary volume are identical
before and after. The same construction works in every fixed
product dimension.

For the four-dimensional product one can, for example,
take \(\alpha=3\), giving \(\beta/4=7/12<2/3\).
By (IH2) no smooth ordinary heat realization of either
full table then has dimension below four, since dimension
three or less forces faster spectral decay. Thus both
competitors already have the same **minimum smooth
dimension four**. The obstruction to bounded-order
recognition does not result from changing that dimension.

### Exact order of the first discrepancy

Denote by \(k_m\) the least number of observations distinguishing
the original sensor and the sensor rotated at \(h_m\), with
arbitrary positive gaps allowed. In fact
\[
                       k_m\sim\frac{\log h_m}{\log\log h_m}.
                                                                  \tag{AH16}
\]
A sharper finite description is the minimum sum of absolute
coefficients among integer relations on \(\mathcal S\) whose
coefficient at \(h_m\) is nonzero modulo four. Indeed any
smaller product has unchanged expansion, whereas each
permitted relation of the indicated length gives a strictly
smaller real part in the signed moment at **every** positive
schedule. There is no cancellation by other relations since
all the old terms were nonnegative.

For the lower bound \(L_m\) in the construction is
eventually nondecreasing and asymptotic to the right hand
side of (AH16). For the upper bound write \(N=h_m\).
Subtract a frequency strictly below \(N\), as large as possible,
and continue greedily on the remainder with repetitions allowed.
At each large current remainder \(x\), the next one is at most
\(C x/\log x\) by the gaps of the support, including at the
first subtraction. Below a fixed threshold use frequency one.
In terms of \(y=\log x\) each step decreases \(y\) by
at least \(\log y-O(1)\). Thus the number of steps is at most
\((1+o(1))\log N/\log\log N\). For an elementary estimate,
until \(y\) is below \((\log N)/(\log\log N)^2\), each
decrease is at least \((1-o(1))\log\log N\); below that
level a fixed positive decrease suffices. This gives a
relation with coefficient one at \(N\), proving (AH16).

There are even integers \(k'_m\ge k_m\) with \(k'_m/k_m\to1\)
such that the total variation distance of the two ordinary
\(k'_m\)-letter distributions satisfies
\[
          -\log\operatorname{TV}(\nu^0_{k'_m},\nu^{(m)}_{k'_m})
                              \sim c h_m^\alpha .               \tag{AH17}
\]
The times in this formula use any one fixed positive heat
tick. To prove it, choose
\(b=\lfloor\sqrt{\log N}\rfloor\) and first subtract \(b\)
copies of the largest available frequency at most \(N/b\).
The new remainder is \(O(N/\log N)\). Complete the relation
by the preceding algorithm. It still uses
\((1+o(1))k_m\) positions including the single \(N\) term.
The sum of the \(\alpha\)-powers of all other frequencies is
\(o(N^\alpha)\): the initial part costs at most
\(N^\alpha b^{1-\alpha}\), and the rest costs at most
the \(\alpha\)-power of its total. The intervening heat
costs are at most \(\tau k'_m N^2=o(N^\alpha)\), since
the partial frequencies never exceed \(N\) in modulus.
The chosen signed moment therefore loses at least
\(\exp(-cN^\alpha-o(N^\alpha))\), including the fixed
contrast factors. This bounds variation from below up to
a factor of two. Conversely couple the same hidden process
and then the emissions using common uniforms. The probability
of a discrepancy is at most \(C k'_m e^{-cN^\alpha}\) by
the uniform sensor change. This proves (AH17).
Thus even at asymptotically the earliest distinguishing
order the difference is extremely small, while the leading
spectral coefficients stay in a fixed nonunit ratio.
