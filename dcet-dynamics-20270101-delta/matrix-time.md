# Relative energy lists at one heat time

At one fixed positive heat time the stationary directed dimension bound \(n\ge d\) holds for **arbitrary finite spectral measurements of full differential rank somewhere** on compact connected normal homogeneous \(d\)-manifolds and their finite free isometric quotients. The finite quotient need not remain homogeneous. The inputs need not include complete representation spaces, nor individual Fourier or weight vectors. This lower bound assumes the stationary concentration (AC2). It also applies under decay at infinity of the one-step oscillation of one nonconstant measured combination. The proof uses neither bounded representation multiplicities nor separation of distinct levels of the positive Casimir.

The key is to identify one finite-dimensional return, with preparation and filtering cost linear in the length of the test. A matrix path is tested after summing all contributions with identical intermediate energies. A finite union of lattice images in the space of **relative** energies admits linear-degree exponential interpolation even when the different lattices are arbitrarily close to one another. Competing paths of smaller rank are removed by a single binomial per path shape. This replaces interpolation at every absolute energy in a large window.

## 1. One-clock assumptions and operator growth

Let \(X\) be closed connected of dimension \(d\ge1\), with nonnegative Laplacian \(L\) and heat step \(K=e^{-L}\) after absorbing the fixed positive sampling time. Use finitely many bounded smooth real marks including the blank, and a countable stationary directed realization of all their positive integer-gap words with bounded site marks. Assume
\[
                 \log N_\pi(e^{-u})=o(u)                           \tag{MT1}
\]
as in [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). Write \(V(a)\) for the largest cardinality of a graph ball of \(a\) jumps, directions forgotten. The microscopic spacing is fixed and no continuous variation of the measured step is used.

**Word growth lemma.** If \(f_1,\ldots,f_d\) are measured linear combinations with independent differentials on a nonempty patch, then for every nonzero \(h\) in the heat image \(K L^2(X)\) the span of half words
\[
             K M_{i_m}\cdots K M_{i_1}h
\]
has dimension at least \(c_d(1+m)^d\) for every \(m\). Each \(M_i\) can be multiplication by one of these combinations or by the blank.

Indeed no nonzero \(v=Kw\) vanishes on a nonempty open set. If it did, all \(L^jv\) would vanish there, by locality. Pair \(e^{-zL}w\) with test functions on the open set. The resulting holomorphic functions for \(\operatorname{Re} z>0\) vanish to all orders at \(1\), hence vanish identically. Successive rescaled limits as \(z\to+\infty\) give vanishing of each eigencomponent there. Unique continuation for the Laplace eigen-equation gives \(w=0\).

For a finite-dimensional subspace \(A\) of that heat image, restrict to a fixed patch where the \(f_i\) are coordinates. Restriction is injective on \(A\) and the restricted continuous-function module under polynomial multiplication is torsion free since every nonzero polynomial in those coordinates is nonvanishing on a dense subset of the patch. This gives
\[
       \dim(A+\textstyle\sum_i f_i A)\ge r+r^{1-1/d},
                    \qquad r=\dim A.                             \tag{MT2}
\]
To see it choose a maximal module-independent sublist among the generators. Relations expressing the remaining generators after clearing denominators embed the module into a finite free module by multiplication by a common nonzero polynomial. In the free module choose a vector-space basis for the image of \(A\) with distinct leading monomials, retaining the component label. Multiplication by the coordinates shifts the exponents. For each finite nonempty set of exponents \(J\) in one component, one coordinate projection deleting that coordinate has at least \(|J|^{1-1/d}\) points by the discrete projection inequality, with the evident interpretation for \(d=1\). Shifting the last point on each corresponding line adds that many new leading indices. Sum over components. This is also the calculation in [the local rank test](review-placement.md). Applying the injective \(K\) to the enlarged span preserves its dimension and puts it back in the heat image. Thus the \(d\)-th root of the dimension grows by at least a fixed positive amount at every step, proving the lemma.

## 2. A conditional test using only measured spectral channels

Let \(P_e\) project to the full energy-\(e\) space. Assume a bounded shift in square-root energy for every measured mark,
\[
            P_b M_i P_a=0\quad\text{if }
                              |\sqrt b-\sqrt a|>B .               \tag{MT3}
\]
A positive-step word thus acts on finite spectral sums by finite spectral sums. The elementary preparation fact used below is that every single-energy projection of such a prepared vector is again preparable, at some finite cost. Insert a polynomial in \(K\) of positive degrees interpolating that projection on its finite support. Exterior positive waits can also be inserted on a fixed prepared spectral vector by the same interpolation.

Fix a list \(i_1,\ldots,i_k\) of measured marks, indexed from the input. For an energy \(e\) and a list \(b=(b_1,\ldots,b_k)\) put
\[
 A_b(e)=P_{e+b_k}M_{i_k}P_{e+b_{k-1}}\cdots P_{e+b_1}M_{i_1}P_e .
                                                                    \tag{MT4}
\]
A missing spectral space gives the zero operator. Each block here includes all matrix channels with these numerical energies. No selection of individual paths inside an eigenspace is assumed. Write \(z(b)=(e^{-b_1},\ldots,e^{-b_k})\). Fix \(b_*\), \(e_*\) and a prepared vector \(v\in P_{e_*}L^2\) such that \(A_{b_*}(e_*)v\ne0\).

For \(R\ge1\) let \(p(R)\) be the smallest coordinate-degree bound for an ordinary polynomial in \(z(b)\) equal to one at \(b_*\) and zero at every other \(b\) with \(A_b(e)\ne0\) for some \(e\le R^2\). Let \(j(R)\) count the distinct \(e\le R^2\) with \(A_{b_*}(e)\ne0\). These are finite by (MT3). An upper estimate may include extra candidate paths when counting either number.

**Theorem MT.** Under the rank hypothesis of §1, there are constants \(c,C>0\), independent of \(m\), such that for large integers \(m\) and \(R=C_0(1+m)\) with \(C_0\) sufficiently large,
\[
           c m^d\le V\big(\lceil C(m+p(R)+j(R))\rceil\big).        \tag{MT5}
\]
In particular if both counts grow at most linearly, a separated bounded-jump placement has \(n\ge d\). More generally if the input chart rank is \(d_0\) only, use \(d_0\) in the power on the left. The proof actually bounds the dimension of the propagated half words from the selected output, regardless of any rank hypothesis.

**Proof.** Write \(p=p(R)\) and \(T=k(p+1)+1\). A monomial with powers \(a_1,\ldots,a_k\) in the polynomial for \(p(R)\) is implemented by waits of lengths \(1+a_j\) at the \(k\) intermediate and output positions and input wait \(T-\sum_j(1+a_j)\ge1\). In the block (MT4) its scalar weight is
\[
                 e^{-Te-\sum_j b_j}\prod_j z(b)_j^{a_j}.
\]
Consequently the common-length combination kills every unrequested \(b\) on inputs through \(R^2\). Precompose with a heat polynomial of degree at most \(j(R)-1\) killing the remaining initial energies except \(e_*\), and normalize at \(e_*,b_*\). The resulting padded operator \(U_R\) agrees on that whole window with
\[
                              A=A_{b_*}(e_*).
\]
No coefficient bound uniform in \(R\) is required. Its adjoint agrees with \(A^*\) on inputs of square-root energy at most \(R-kB\): inputs beyond the original window cannot reach that smaller window, since the number of nonblank marks is still only \(k\).

Let \(Z_j\) range over half words of length \(m\) in §1 and set \(W_j=Z_j U_R\). On the fixed input energy \(e_*\), every \(W_i^*W_j\) returns to that energy, by (MT3) and the equality for the adjoint above once \(\sqrt{e_*+b_{*,k}}+2mB\le R-kB\). Take \(E\) to be the span generated by \(v\) and all its iterated images under these return maps. It has a prepared basis and dimension at most \(\dim P_{e_*}L^2\), independent of \(m\). The vector \(Av\) is nonzero and has finite spectrum. Thus at least \(c_d m^d\) of the restrictions \(W_j|_E\) are independent by §1. The [finite return estimate (TR1)](review-tick.md) gives (MT5), absorbing the fixed input multiplicity into the constant. That estimate takes a repetition limit for each fixed \(m\); potentially very large coefficients at this \(m\) are harmless. \(\square\)

## 3. Elementary interpolation and the normal homogeneous case

For a fixed finite set of shapes of energy data of the form
\[
              b=c+A x,\qquad
            x\in\mathbb Z^r,\quad |x|\le C R,
\]
with every \(A\) injective over \(\mathbb R\), one has \(p(R)=O(1+R)\). It suffices that all other shapes lie on fixed rational-affine hyperplanes \(u\cdot b=u\cdot c\), \(u\in\mathbb Z^k\), not containing the target. These latter shapes are killed by single Laurent binomials. For each injective shape the image lattice has a fixed positive separation, including the target if adjoined to this translated lattice. **There is no need for separation between different shapes.**

Here is a direct linear-degree interpolation proof on each such separated set \(S_R\), including the target, inside a box of radius \(C'R\). For each \(y\in S_R\) take a nearest integer vector \(u_y\) to \(My\) with large fixed \(M\). Scale the rows and columns of the matrix \([e^{u_y\cdot x}]_{y,x\in S_R}\) to give
\[
             \exp\!\left(-\tfrac{M}{2}|x-y|^2
                              +(u_y-My)\cdot(x-y)\right).
\]
Its diagonal equals one. The off-diagonal absolute row sum is below \(1/2\) for large \(M\), by packing in annuli of width the given separation. This proves invertibility. Choose cardinal polynomials for the target, multiply over the fixed shapes and clear Laurent denominators by a common monomial. The degree is linear, independently of how close the different lattices come.

### 3.1. Producing one suitable observed path

For example let \(Y=G/H\) be a compact connected normal homogeneous space of dimension \(d\) with connected transitive group \(G\), and allow any finite free isometric quotient \(X\) carrying finite spectral marks of full differential rank somewhere. Work on \(Y\) with their lifts. Label the isotypic spaces by highest weights in the generated lattice of rank \(r\); use a fixed integral basis. Their energies have the form \(E(x)=x^\top Qx+\ell(x)\) with \(Q\) positive definite by the Casimir formula. The marks move labels by bounded amounts by tensor reciprocity, so (MT3) holds.

Order labels by a translation-invariant total order strictly increasing in all positive simple-root directions. The leading label of a product of two nonzero finite sums is the sum of the leading labels. For the top summands, translate both by a common group element making their highest components nonzero. This is possible on an open dense set by irreducibility and analyticity. The product of those two components is nonzero by analyticity and connectedness. No lower type can supply that weight. This argument works for arbitrary multiplicities.

There is a useful direct multiplicity count. Every occurring block of size \(|x|\le M\) has dimension \(O((1+M)^{d-r})\). Indeed take \(r\) independent occurring weights. Their nonnegative integer combinations with coefficients through \(M\) give order \(M^r\) distinct occurring labels by the highest product argument. For each such label \(y\), multiply the entire block at \(x\) by one nonzero function in the block at \(y\) and project onto \(x+y\). The result is injective by the same argument on every nonzero input. These distinct targets lie in an \(O((1+M)^2)\) energy window. The full Weyl upper count proves the claim.

The algebra of polynomials in the measured functions through degree \(M\) has dimension at least \(c M^d\) by the chart hypothesis and uses labels of size \(O(1+M)\). Successive elimination in leading order and the block count imply that its possible leading labels over all degrees span the rank-\(r\) weight space. Otherwise the dimension would be \(O((1+M)^{d-1})\). Fix polynomials with independent leading labels \(v_1,\ldots,v_r\). Starting with a product having leading label \(x_*\) in their nonnegative integer span, project to its energy. Multiply successively by these \(r\) polynomials, projecting after each to energy \(E(x_*+p_j)\), \(p_j=\sum_{i\le j}v_i\). Every projection retains its leading label by the product calculation. This holds for the lifted words themselves. Individual projections onto the auxiliary group types need not descend.

Expand each polynomial into ordinary measured products, resolving every internal numerical energy. Some resulting path gives a nonzero output on the chosen starting vector. Identities may be inserted to keep each of the \(r\) designated endpoints. The possible cumulative displacement tuples of all these fixed expansions lie in a fixed finite set. With a displacement matrix \(P\) whose rows are the cumulative shifts \(w_j\), the relative energy data are
\[
                b=c_P+2 P Q x,\qquad (c_P)_j=E(w_j).
\]
For each possible deficient tuple on the designated positions choose a nonzero integer relation among its rows. On the actual target rows \(p_j\) this relation does not vanish. As \(Q\) is nonsingular, equality with that competing constant excludes only a proper affine hyperplane of \(x_*\). Choose \(x_*\) avoiding the finitely many hyperplanes, possible in the nonnegative integer span of the \(v_i\). Every full tuple of deficient rank is now killed by the preceding binomial argument. Every remaining tuple has injective \(2P Q\), so gives linear interpolation cost and at most one possible initial label for the target data. Thus \(j(R)=O(1)\) and (MT5) gives the dimension bound.

The joint highest-weight treatment of [chain-cut](chain-cut.md) independently proves the lower bound in greater geometric generality, including indefinite quadratic parts and irrational radicals. The argument just given supplies an elementary alternative in the nonsingular case. Combined with [NH](normal.md) and [the decaying construction](review-tick.md), this also removes the multiplicity-free qualification for normal homogeneous upper examples: NH labels meet (TR6) by linear degree bounds in the highest weight and the Casimir lower bound.

## 4. A separating one-clock example without finite spectral propagation

A single measured step can have an exact bounded-jump realization even though the first multiplication from the unit reaches **infinitely many distinct energies**. The example has a scalar analytic kernel and two separating analytic coordinates. The semigroup is the Poisson semigroup \(e^{-t\sqrt{-\Delta}}\) on the circle. Its nonlocal generator matters: this is not a counterexample about the Laplace–Beltrami generator.

Use normalized Haar measure, \(e_n(\theta)=e^{in\theta}\) for \(n\in\mathbb Z\), and put \(K e_n=q^{|n|}e_n\), \(0<q<1\). This is the step at time \(-\log q\); its square root has the strictly positive Poisson kernel with parameter \(\sqrt q\). Fix \(0<a<1\) and use the two real coordinates
\[
     f=\operatorname{Re}\frac{1+ae^{i\theta}}{1-ae^{i\theta}},
       \qquad
     g=\operatorname{Im}\frac{1+ae^{i\theta}}{1-ae^{i\theta}} .
\]
The pair is injective by the fractional linear formula. Their Fourier coefficients are \(a^{|n|}\) and \(-i\operatorname{sgn}(n)a^{|n|}\), with the zero coefficient of \(g\) equal to zero. Take any finite likelihood alphabet in the real span of \(1,f,g\) spanning that space, deleting zero letters. For example take the four functions \((1\pm\epsilon f)/4,(1\pm\epsilon g)/4\) for small \(\epsilon>0\).

**Theorem PO.** At this one step there is a stationary exact directed realization of all words in **one** separated coordinate with bounded jumps and strictly positive emissions approaching any prescribed strictly positive probability vector at an exponential spatial rate. The stationary masses have exponential spatial tails. More generally, in \(n\ge1\) placement coordinates the sharp exponential powers in the mark-deviation problem are
\[
                             0<\beta\le n .                       \tag{MT6}
\]
Yet no finite-dimensional common concentrated directed realization exists at mixed positive times with a positive accumulation point. The difference is between one clock, with all integer gaps, and that mixed-time requirement.

### 4.1. A non-spectral flag of bounded width

On each of the two Fourier rays use sequences
\[
          v_l(j)=b^j q^{lj},\qquad b=a\sqrt q,\quad j\ge1,\ l\ge0.
\]
Let \(F_m\) be the span of the constant and the first \(m\) sequences on each separate ray, meaning \(0\le l<m\). The sequences on one ray are independent by interpolation in \(q^j\). The spaces are real under conjugation and have dimensions \(1+2m\). They exhaust a dense subspace: a vector orthogonal to every ray sequence gives a power series analytic on the unit disk vanishing at \(bq^l\) for every \(l\), hence identically zero.

Each of the three self-adjoint transfers
\[
                     K,\quad K^{1/2}M_fK^{1/2},
                                  \quad K^{1/2}M_gK^{1/2}
\]
maps \(F_m\) into \(F_{m+1}\). The blank simply increases \(l\) by one. The images of the constant under the other transfers are combinations of the two \(v_0\)'s and the constant. For an input ray sequence, output on the opposite ray is a multiple of \(v_0\), since the Fourier separation is \(j+k\) there. On the same ray split the sum over input index \(k\) into \(k<j,k=j,k>j\). The unsigned summands for \(k\le j\) are \(b^j q^{(l+1)k}\). For \(k>j\) they are
\[
                  b^j q^{(l+1)j}\,(a^2 q^{l+1})^{k-j}.
\]
Summation yields a combination of \(v_0,v_{l+1}\); the three factors for \(g\) are constant on each part. The output at zero is free. This proves the claim. Hence in a real orthonormal basis of the successive differences \(F_m\ominus F_{m-1}\), beginning with the unit, all transfers are block tridiagonal of width two per positive site. The basis is **not** a heat eigenbasis.

### 4.2. Bounds in the flag

Two elementary estimates ensure uniform positivity in the forthcoming realization. First, any unit vector \(\phi\) of \(F_m\) has \(\|\phi\|_\infty\le C\sqrt{1+m}\). On one ray write its coefficients as \(b^j P(q^j)\) for a polynomial of degree \(<m\). For \(j>m\), the Lagrange factor on the first \(m\) nodes for index \(i\) satisfies
\[
       |L_i(q^j)|
            \le C_q q^{(m-i)(m-i+1)/2},\qquad
       C_q=\prod_{k=1}^\infty(1-q^k)^{-2}<\infty .
\]
Indeed for earlier nodes the numerator is at most \(q^k\), and for later nodes the denominator contributes \(q^i(1-q^{k-i})\), producing the indicated triangular power. Thus the ray coefficients beyond \(m\) are bounded by \(C b^{j-m}\) by interpolation and \(|\widehat\phi(i)|\le1\). The first \(m\) each side are summed by Cauchy–Schwarz.

Second, writing \(J_m\) for orthogonal projection onto \(F_m\), the same interpolation with initial coefficients one at \(i\), zero at the other nodes gives
\[
             \|(I-J_m)e_{\pm i}\|
                 \le C b^{m+1-i} q^{(m-i)(m-i+1)/2}
                              \qquad (1\le i\le m).
\]
It follows that
\(\|K^{1/2}(I-J_m)\|\le C e^{-c m}\):
on the first \(\lfloor m/2\rfloor\) modes of each ray use this estimate and sum the squared errors; on the remaining modes use the Fourier diagonal bound for \(K^{1/2}\). Consequently the matrix entries of every transfer between levels \(j,k\) are at most \(C e^{-c(j+k)}\), by applying the half-step on both sides. Together with the sup norm bounds this gives absolute uniform convergence of the kernel expansions to the true continuous transfer kernels.

### 4.3. Positive implementation with a nondiagonal blank

The following details are needed because the blank has nonzero off-diagonal entries in the new basis. Fix \(m\) large and split at \(F_m\). For each likelihood use its true transfer \(X_i=K^{1/2} M_i K^{1/2}\). Its low compression in a finite evaluation grid has entries at least \(c_* w_s\) for fixed \(c_*>0\), by uniform convergence and strict positivity of each limiting kernel. The grid integrates all products of two low basis functions exactly. In particular the sum \(R\) of the low transfers is stochastic with those grid weights because the unit belongs to \(F_m\) and \(K1=1\).

Group the high levels \(j>m\) at positive addresses \(1+\lfloor(j-m-1)/m\rfloor\). A mixed entry can involve only the first address, and high neighbors move at most one address. Use the reversible scalar carrier with balanced root vectors of [O14–O16](one-tick.md), choosing the root closeness and the fixed power for this interaction radius before the final large \(m\). Assign orthogonal signs within each high address. Apply the low localization (O15) to the [edge formula (C5)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) with the two true mixed blocks and high block of each \(X_i\). The number of labels per cell is finite at fixed \(m\), and the sum of all high or mixed corrections tends uniformly to zero with \(m\) by §4.2 and the missing long entries. The carrier supplies a fixed strictly positive lower bound on each potentially affected edge before the terminal grid and sign weights. Thus every likelihood matrix is strictly positive there for one fixed large choice.

On summation over letters the low correction vanishes. The total low-to-high block, although potentially nonzero, kills the constant by sign averaging. The high-to-low block kills the constant by \((I-J_m)K1=0\), using the exact low quadrature. The high-to-high block has zero average against each end's signs. The same calculation at the other end uses \(K^*1=1\). Hence the summed edge kernel is stochastic and stationary for the product of the scalar, quadrature and sign laws. The ordinary low intervals contract by \(\rho B^j a_0=b_0 B^j1=b_0 B^j a_0=1\), including zero length, with the notation of (O15). This proves word equality for arbitrary products of the actual transfers, including blanks. No diagonality of the blank is required for that calculation.

The ratios of letter entries to the blank entries approach any prescribed positive vector \(q_i\) exponentially in the receiving address by §4.2; outside the root neighborhood only the high-to-high corrections remain. The destination-dependent arrival splitting of (O16) gives positive site emissions with that same rate and does not increase the number of slots per address beyond a finite bound. The carrier has exponential stationary tails, retained after splitting. The bounded-multiplicity placement (O20) with starting dimension one then gives decay exponent \(n\) in every dimension \(n\ge1\).

### 4.4. Sharpness, including one-step oscillations

Consider a real combination \(F=c+u f+v g\) with \((u,v)\ne(0,0)\). On the positive ray the matrix of \(X=K^{1/2}M_FK^{1/2}\) after removing factors \(q^{j/2},q^{k/2}\) has entry \((u-i v)a^{j-k}\) for \(j>k\), and its conjugate with exponent \(k-j\) for \(k>j\). For a fixed large integer \(L_0\), use columns \(k=L_0,2L_0,\ldots,NL_0\) and rows \(j=k+1\). The diagonal is a fixed nonzero constant, while both off-diagonal absolute row and column sums tend uniformly to zero as \(L_0\) increases by geometric decay. Reinstating the two factors gives \(s_N(X)\ge c_1 e^{-C_1 N}\).

For \(Y=[K,X]\), remove instead the factors \(q^j,q^k\). The remaining matrix is Toeplitz, with coefficients \(d_l\) at difference \(l=j-k\) given by
\[
  d_l=(u-i v)\big((a\sqrt q)^l-(a/\sqrt q)^l\big)\ \ (l>0),
       \qquad d_0=0,\qquad d_{-l}=-\overline{d_l}.
\]
These coefficients can grow. Apply to its rows the fixed polynomial in the forward row shift with roots
\(a\sqrt q,\ a/\sqrt q,\ (a\sqrt q)^{-1},\ (a/\sqrt q)^{-1}\).
The resulting difference sequence has finite support and is nonzero. Otherwise the original two-sided sequence would satisfy the same recurrence everywhere. The positive half determines its unique two-sided extension since the constant coefficient is nonzero. That extension grows towards negative infinity with leading rate \((a\sqrt q)^{-1}\), strictly larger than both rates \(a\sqrt q,a/\sqrt q\) on the actual negative half, a contradiction. This argument includes \(a=\sqrt q\).

Use \(N\) columns with a fixed spacing larger than twice the support diameter plus ten. Choose the corresponding rows at any one nonzero difference of the filtered sequence, starting well away from zero. The resulting \(N\)-square minor is a nonzero scalar identity. The row filter has fixed norm, uses only indices through \(O(N)\), and the two removed diagonal factors have inverse norms at most \(e^{C_2 N}\) on these finite sections. Thus \(s_N(Y)\ge c_2 e^{-C_3 N}\).

The tuple is cyclic by separation and injectivity of \(K\). The normal-operator residue argument and singular-value product estimate of [one-tick §§10,12](one-tick.md) apply to these two lower bounds. The decreasing rearrangements of a vanishing measured deviation or a vanishing one-step oscillation cannot decay faster than \(c e^{-Cj}\). Packing gives (MT6), including if only the root mean square or the mean absolute one-step oscillation of one nonconstant combination is prescribed. The converse follows from §4.3 and bounded jumps.

Finally, the positive-time semigroup acts on the \(j\)-th Fourier mode by \(e^{-s|j|}\). The vectors \(K_s f\) span an infinite-dimensional space already at depth one over any infinite set of different times: restriction to the first \(N\) positive modes gives a Vandermonde matrix up to nonzero row and column scalings. At a positive accumulation point the mixed rank inequality [AC3 and R1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md) applies. Its proof uses only bounded marks, the norm-closed linear span of samples containing the constant projection, stationarity, polynomial packing and (MT1). The span requirement holds here by norm analyticity on the right half-plane and convergence to the constant projection at positive infinity. Thus no such mixed realization exists, in any finite dimension.

In particular any finite list of commensurate positive times can use the one-coordinate construction at their common substep, taking the corresponding integer powers of its transition. The list has a common finite jump bound because it is finite. Conversely, even an infinite list of rational multiples in a compact positive interval fails the concentrated mixed-time test if it contains infinitely many distinct times. The example does not decide the case of a finite rationally independent pair.

## 5. What remains without finite energy propagation

The following necessary condition needs no bandwidth, exact return, or representation assumption. It bounds the spectrum of the map sending a short operator to its action on the unit. This is a quantitative substitute for finite word-span rank. Assume the positive self-adjoint step is injective and Hilbert–Schmidt, with simple constant, on its reached space. Let \(\mathcal U_m\) be the span of nonempty products of at most \(m\) symmetric letter transfers \(K^{1/2} M_i K^{1/2}\), including the blank transfer \(K\) itself. Give it the Hilbert–Schmidt norm. Set
\[
         J_m:\mathcal U_m\longrightarrow\mathcal H,\quad A\mapsto A1,
                \qquad s_j=s_j(J_m).
\]
These data are intrinsic to the reached heat and multipliers, hence to the stationary words by their cyclic Gram representation. In particular \(\|J_m\|\le1\). Write \(1>e^{-\lambda_1}>e^{-\lambda_2}>\cdots\) for the **distinct** nonconstant multipliers of the reached step, omitting multiplicities. We state the infinite-spectrum case.

**Theorem MA.** Under (MT1), choose integers \(l,q\ge1\). Put \(L=m+l+q\). If \(s_j>0\), then
\[
     \frac{j}{(1+\epsilon)\sqrt{1+\epsilon^2}}\le V(2L),\qquad
     \epsilon=C_K e^{-q\lambda_{l+1}}\sqrt j/s_j,                \tag{MT7}
\]
where \(C_K\) is independent of \(l,q,m,j\). In particular for a Laplacian on a closed \(d\)-manifold, for all sufficiently large \(m\),
\[
         \sum_{j>3V(6m)}s_j^2\le C e^{-c m^{1+2/d}}.              \tag{MT8}
\]
Thus the images of **all** Hilbert–Schmidt unit combinations of these short operators lie within \(C e^{-c m^{1+2/d}}\) of a single subspace of dimension at most \(3V(6m)\), changing constants if necessary. The distinct-energy sequence in (MT7) can improve the exponent substantially.

**Proof.** On the reached space put \(\Pi=1\otimes1\) and form
\[
            H=K^q\prod_{i=1}^l
                          \frac{K-e^{-\lambda_i}I}{1-e^{-\lambda_i}} .
\]
It fixes the unit. On higher levels the factors have absolute value at most \(e^{-\lambda_i}/(1-e^{-\lambda_i})\), exceeding one only for a fixed finite set of indices. Hence \(\|H-\Pi\|\le C_K e^{-q\lambda_{l+1}}\).

Take \(j\) orthonormal right singular vectors of \(J_m\) for its leading singular values. Divide each by its singular value to obtain \(A_i\in\mathcal U_m\) with \(u_i=A_i1\) orthonormal. Write
\[
      W_i=A_i H=u_i\otimes 1+E_i,\qquad
      E_i1=0,\qquad\sum_i\|E_i\|_{\rm HS}^2\le\epsilon^2 ,
\]
where \(u\otimes v\) denotes the operator \(x\mapsto \langle v,x\rangle u\). The block matrix \([W_i^*W_j]\) has norm \(\|\sum_i W_iW_i^*\|\le1+\epsilon^2\), since the cross terms vanish. The transposed block array \([W_j^*W_i]\) has norm at most \((1+\epsilon)^2\). Indeed the leading array is diagonal with \(\Pi\) on the diagonal, and each linear cross array has squared Hilbert–Schmidt norm at most
\(\sum_{i,j}\|E_i^*u_j\|^2\le\epsilon^2\)
by orthonormality. The quadratic array has Hilbert–Schmidt norm at most \(\epsilon^2\). In particular transposition has not incurred an extra numerical dimension factor.

In the alternating \(k\)-pair trace test use the actual unit at both ends. Its trace is
\[
       \left\langle1,\Big(\sum_i W_i^*W_i\Big)^k1\right\rangle
             \ge \left(\sum_i\|W_i1\|^2\right)^k=j^k
\]
by positivity and Jensen. Its norm for even \(k\) is at most
\(\big((1+\epsilon)\sqrt{1+\epsilon^2}\big)^k\)
by the two array estimates. All products are words in the symmetric transfers, whose scalar unit pairings equal the measured words. A hidden letter uses one step in the forward evaluation \(P D_i\). Formal reversals do not require a hidden adjoint, and consecutive cuts have distance at most \(2L\). First-cut concentration and the same trace argument as (TR1) prove (MT7).

Take \(l=q=m\). If \(j>3V(6m)\) then \(\epsilon>1\) because \(2\sqrt2<3\). The Laplace Weyl upper count gives \(\lambda_{m+1}\gtrsim m^{2/d}\), also for a proper reached subspace. Thus \(s_j\le C_K\sqrt j\exp(-c m^{1+2/d})\) on the indicated tail. The total number of indices is at most exponential in \(m\) by the fixed finite alphabet. This proves (MT8).

The argument allows replacing \(H\) by any signed polynomial of the stated jump cost fixing the unit; the actual error used is \(\sum_i\|A_i(H-\Pi)\|_{\rm HS}^2\). It can therefore exploit near cancellations on the particular incoming energy channels. This restriction concerns how operators of bounded **Hilbert–Schmidt norm** reach their outputs. Exact vector identities may require coefficients or operator norms too large for such a conclusion. The preceding Poisson example shows directly why one-time localization need not imply finite spectral propagation in the general positive-kernel setting.
