# What the cubic precision exponent sees on homogeneous spaces

Use the strictly positive spanning readout, fixed heat step \(K=e^{-t\Delta}\) with \(\Delta\ge0\), prediction Gram geometry and error criterion of [Theorems 9](precision.md) and [10](approximation.md). Write \(L=\log(1/\delta)\). A band here includes the entire Laplace cutoff through its highest energy. The only scale varied is the accuracy.

## 1. A dimension theorem without multiplicity assumptions

**Theorem HP.** On every compact connected normal homogeneous space with a nonconstant band, let \(d\) be the dimension of the quotient separated by that band. Then
\[
  N_{\rm lin}(\delta)\asymp L^{d/3},\qquad
  \mathcal H(\delta)\asymp L^{1+d/3},\qquad
  s(\delta)\asymp L^{d/3}.
\]
The site lower bound uses only word probabilities and allows arbitrary finite hidden Markov models. The upper bound retains positivity, reversibility, positive semidefiniteness and the complete cutoff. For fixed separation and unrestricted finite jump cap, the minimum diameter in \(n\) coordinates has order \(L^{d/(3n)}\) in spacing units.

Indeed the joint evaluation of the band maps \(G/H\) equivariantly onto one compact orbit \(G/J\). With the induced normal metric, the Laplacian on that quotient is the same group Casimir on pullbacks. Its cutoff pulls back into the original cutoff, and conversely every observed function descends. Thus we may assume an embedding and use normalized invariant measure. For the Casimir framework, Weyl counting and related band-product bounds see [Geller and Pesenson, §§2, 4, 6](https://arxiv.org/abs/1002.3841).

**Upper estimates.** Write \(E_R\) for the space of frequencies \(\sqrt\lambda\le R\) and \(B>0\) for the highest observed frequency. We need the additive bound
\[
                         E_R E_S\subseteq E_{R+S}.
\]
On \(E_R\otimes E_S\) the infinitesimal generators are \(D_i\otimes I+I\otimes D_i\), indexed by an orthonormal Lie algebra basis. The column of these operators has norm at most \(R+S\) by the triangle inequality, since its squared norm on each factor is controlled by the Casimir. Multiplication intertwines the group actions, proving the bound. Duality bounds the change of frequency in either direction by \(B\) per letter.

For a normalized history write \(u\) for the density just before its last propagation, after multiplying by the last likelihood and normalizing. Intermediate propagations can be full heat or its truncation to \(E_R\), once \(R\) is large. These kernels have common positive lower and finite upper bounds by uniform heat convergence. The \(L^2\) norm of every initial or intermediate prediction is therefore bounded. Projecting the last multiplication onto frequencies \(\ge r\) only uses input frequencies \(\ge r-B\). Iteration, charging a bounded multiplier norm at each step and heat on the intervening frequencies, gives
\[
 \|\mathbf1_{\sqrt\Delta\ge r}u\|_2
 \le \exp\left[-t\sum_{i\ge1}(r-iB)_+^2+O(1+r)\right]
 = \exp[-t r^3/(3B)+O(1+r^2)].
\]
For histories too short to reach \(r\) the projection vanishes. Extra blanks are harmless. The same bound applies after the final propagation.

Truncation at \(R=C L^{1/3}\) with \(C\) sufficiently large and Weyl counting give the linear upper bound. Covering the bounded truncated set in its \(O(R^d)\)-dimensional ball gives the entropy upper bound. Across one deleted middle propagation the log probability changes by at most the product of the two pre-propagation tails divided by the common kernel minimum. Thus the uniform-history argument in [Theorem 10, §§3–4](approximation.md) applies. Positive cubature exact on \(E_{2R+B}\) realizes every truncated update with \(O(R^d)\) nodes by the additive bound. Packing and separated grid placement give the diameter assertion once we prove the site lower bound.

**Undoing heat by rotating entire words.** Let an unnormalized word vector be \(W1\), with \(W\) a composition of \(K M_a\) for readout likelihoods \(a\). Every product of \(j\) uniformly bounded band letters can be written as a combination of such vectors of length \(j\) with coefficient absolute sum at most
\[
                   \exp\left[t B^2\sum_{i=1}^j i^2+O(1+j^2)\right].       \tag{H1}
\]
At step \(i\), multiply the previously reconstructed product by the next letter and apply \(K\), expanding the letter in the alphabet at bounded cost. On \(E_{iB}\) the inverse heat equals integration of translates against
\[
       \sum_{\sigma}e^{t\lambda_\sigma}\dim(\sigma)\,
                                  \overline{\chi_\sigma(g)}\,dg ,
\]
by character orthogonality. The sum is over distinct occurring complex irreducibles, with their scalar Casimir energies. The total variation is at most \(e^{t(iB)^2}\dim E_{iB}\) by the unit \(L^2\) character norms. Translating a word translates each likelihood in the same finite band and costs at most \(C^i\) upon re-expansion. Integration just integrates the finitely many word coefficients. Taking real parts for real products, multiplying the bounds and using Weyl counting proves (H1). This step needs neither simple spectrum nor a lower bound on nonzero eigenvalue gaps.

Choose \(d\) real band coordinates independent in one chart. Their joint distribution dominates a constant times Lebesgue measure on a small box by the inverse function theorem. Polynomials of total degree \(\le r\) in them have dimension \(\binom{r+d}{d}\). Each \(L^2\)-unit polynomial has monomial coefficient sum \(\le e^{O(1+r)}\). Indeed its box norm is bounded, and the box-orthonormal tensor Legendre polynomials have that coefficient bound by the three-term recurrence and a fixed affine rescaling. Consequently (H1) recovers an orthonormal basis of this space at cost \(e^{O(1+r^3)}\) per vector. With \(r=\lfloor cL^{1/3}\rfloor\) and small \(c>0\), this is at most \(e^{L/4}\).

The absolute convex hull of normalized predictions therefore contains each of the corresponding axes at radius \(e^{-L/4}\), since \(W1=p(w)v_w\). The trace and difference-body volume arguments in [Theorem 9, §4](precision.md) give the two lower bounds. Pairing the **unnormalized** expansions across one blank gives a word matrix within \(e^{-L/2}\) entrywise of an identity of size \(\asymp r^d\) for any approximating model. Its cut rank gives the site lower bound as in [Theorem 10, §1](approximation.md). This proves HP.

## 2. Leading constants for products of rank-one spaces

Let \(X=\prod_{i=1}^p X_i\) be any product of round spheres (including circles) and real, complex, quaternionic or Cayley projective spaces with arbitrary positive metric rescalings. Discard unseen factors. Write \(d_i=\dim X_i,\ d=\sum d_i\), and index the distinct energies on factor \(i\) by \(j\ge0\),
\[
        \lambda_i(j)=a_i j^2+b_i j,\qquad a_i>0,\quad b_i\ge0.
\]
Let \(D_i\) be the leading coefficient in the cumulative dimension through degree \(j\), asymptotic to \(D_i j^{d_i}\) by Weyl's law. The observed multidegrees form the downward closed set
\[
 A=\{q\in\mathbb N_0^p:\lambda(q):=\textstyle\sum_i\lambda_i(q_i)\le B^2\},
 \qquad e_i\in A.
\]
For \(x\ge0\) use absolutely continuous paths in the orthant from \(x\) to zero in any finite time, extended by zero. Define
\[
 F(x)=\inf_{-y'\in\operatorname{conv}A}\int_0^\infty Q(y(u))\,du,\qquad
 Q(z)=\sum_i a_i z_i^2,\qquad
 V=\int_{\{x\ge0:F(x)\le1\}}\prod_i (d_iD_i x_i^{d_i-1})\,dx.       \tag{H2}
\]
These paths calculate a cost in the **degree indices** of one fixed experiment.

**Theorem HC.** Equations (19) and (22) hold with this \(V\). In particular
\[
 N_{\rm lin}\sim V(L/t)^{d/3},\qquad
 \mathcal H\sim \frac{3V}{d+3}\,L(L/t)^{d/3},\qquad
 1\le\liminf\frac{s}{V(L/(2t))^{d/3}}
 \le\limsup\frac{s}{V(L/(2t))^{d/3}}\le 2^d.
\]
For one factor with highest observed degree \(h\), \(F(x)=a_1 x^3/(3h)\). For example the first band on \(\mathbb{CP}^2\), with the unit-sphere quotient metric, has \(V=(3/4)^{4/3}/4\). In fact phase-invariant sphere harmonics have equal holomorphic and antiholomorphic degrees \(j\), giving energies \(4j(j+2)\). The cumulative space consists of restrictions of all bidegree \((j,j)\) polynomials, by homogenization with \(|z|^2\). Its dimension is \(\binom{j+2}{2}^2\), since homogeneous restriction is injective.

**Harmonic inputs.** In each factor the degree-\(j\) projection kernel is a polynomial of degree exactly \(j\) in a fixed normalized zonal variable \(z=z(x,y)\) ranging through \([-1,1]\). This is the [Jacobi addition formula, pp. 13–14](https://arxiv.org/pdf/1211.5171#page=13), with the even polynomial on real projective space rewritten in the doubled angle, and the cosine formula on a circle. In particular \(z(\cdot,y)\) is in the first band. The product of degrees \(i,j\) has no component above \(i+j\). Indeed the integral over both kernel variables of the three projection kernels of degrees \(i,j,k\) is a sum of squares of triple integrals, zero if \(k>i+j\) by orthogonality of the zonal polynomials. Symmetry gives the corresponding lower degree bound.

The projection kernel is bounded by the degree multiplicity by transitivity and Cauchy–Schwarz. Its monomial coefficient sum is therefore \(e^{O(1+j)}\) by the box estimate above. Reproducing a unit vector in multidegree \(k\) by the product kernel expresses it as an integral of monomials \(\prod z_i^{r_i}\), \(0\le r_i\le k_i\), at total coefficient cost \(e^{O(1+|k|_1)}\).

**Exact path costs.** Let \(C(k)\) be the minimum sum of \(\lambda\) at successive landings along an increasing path from zero to \(k\) with nonzero increments in \(A\). Put \(r=|k|_1\). Every path ending at \(k\) pays at least \(C(k)\) on its last \(r\) propagations, padding shorter histories at the initial zero. To see this, traverse backwards and keep only coordinate decreases, clamped at zero. The new path stays coordinatewise below the old one and the retained decrements are allowed. If the residual is \(z\), there are at most \(r-|z|_1\) nonzero moves. Remove stays and complete with unit decrements. Each removed stay cost at least \(\lambda(z)\), which pays for each added move. Here backward costs are charged before moving.

For any unit multidegree-\(k\) axis the uniform prediction coefficient bound is \(e^{-tC(k)+O(1+r)}\), since the last \(r\) steps have bounded branching in degree blocks and bounded normalized multiplication norms. With the last propagation absent add \(t\lambda(k)\) to the exponent. Conversely the axis has an unnormalized word expansion of cost
\[
                         e^{tC(k)+O(1+r^2)}.                    \tag{H3}
\]
Use a minimizing path and distribute each zonal monomial's exponents among its increments, never exceeding an increment coordinatewise. Each resulting factor is in the observed band by degree addition. At each prefix \(q\), the current product has multidegrees \(\le q\), so undoing heat in (H1) now costs at most \(e^{t\lambda(q)}\) times a polynomial in \(1+r\) before the translation cost. Sum over the reproducing integral. This proves (H3) even when different multidegrees have coincident energies.

**Passage from integer costs to (H2).** \(F\) is convex by averaging paths, homogeneous of degree three by rescaling space and time, and comparable to \(|x|_1^3\) by bounded speed and unit moves. It is coordinatewise nondecreasing by clamping paths, and continuous up to the boundary since a coordinatewise excess can first be removed at unit speed. Uniformly in \(k\),
\[
                         C(k)=F(k)+O((1+r)^2).
\]
Linear interpolation of a backward integer path gives \(F(k)\le C(k)\). For the reverse estimate, use a path within one of the infimum. It can have duration at most \(r\) by replacing time \(du\) by \(\min(1,|y'|_1)du\), skipping rests. At slow points the new speed belongs to the simplex of unit moves. Pad with zero velocity to time \(r\). Express each unit interval's decrement as a convex combination of moves in \(A\), including zero. For each move separately, round its **cumulative** coefficient down at each integer time. Append the increases of these integer counts to one list, in any order within each interval.

By time \(j\) the list has length between \(j-|A|\) and \(j\), and its total decrement is coordinatewise below \(k-y(j)\) by a bounded amount. The terminal residual is therefore bounded and integral. Append unit moves to remove it. After \(j\) list entries the position differs from \(y(j)\) by \(O(1)\), since at most \(|A|\) additional moves beyond the time-\(j\) list were taken, with both paths padded at zero if necessary. Thus the quadratic costs differ by \(O(1+r)\) per step, including the bounded change within each unit interval. Linear energy terms cost \(O((1+r)^2)\) in total. Removing any zero moves only improves the estimate.

Consequently the multiplicity count for \(C(k)\le S\) is \(\sim VS^{d/3}\) by product Weyl counting on boxes and approximation of the sublevel body, whose boundary has measure zero by homogeneity. The \(O(r^2)\) losses in (H3) and the middle-step estimate are lower order. The arguments of [Theorem 9, §4](precision.md) and [Theorem 10](approximation.md) now apply at fixed relative slack, with one cubature detail. Products of two retained blocks and a letter lie coordinatewise below the sum of their indices. Convexity and downward closure put all these indices in the doubled limiting body with \(o(1)\) relative padding, costing at most \(2^d+o(1)\) times the retained dimension. This proves HC.

## 3. A short constant projection and the critical displacement law

**Theorem HJ.** On all products in HC the jump law [Theorem 11, (24)](jump-precision.md) holds, including \(A_{\min}\asymp(\log L)^{1/d}\) in the critical placement dimension \(n=d\). The upper construction is [the spatial extension, §2](upper-review.md). The point here is the lower bound. It uses only word errors, stationarity and reversibility of the hidden chain with state-dependent readout. The same argument handles maximum word length \(N\) by replacing \(L^{1/3}\) by \(\min(N,L^{1/3})\) in the lower bound.

**Filter lemma.** On inputs of multidegrees \(0\le j_i\le M\), the orthogonal projection to constants is an exact linear combination of words of length \(O(\sqrt M)\), with coefficient absolute sum at most \(e^{O(M^{3/2})}\). The operator words have heat steps at both ends, so insertion between other letters uses strictly positive gaps.

First work on a single factor and put \(h_j=\exp[-t(aj^2+bj)]\). Fix a zonal variable \(z\) from §2. Start with \(k=\lceil\sqrt{2M}\rceil\) multiplications by \(z\), alternating with \(k+1\) heat steps, one at each end. On a degree path \(j_0,\ldots,j_k\), write \(H_i=h_{j_i}\). An additional blank at position \(i\) supplies a factor \(H_i\). Form the homogeneous polynomial
\[
       \prod_{i=0}^{k-1}(H_i-H_{i+1})
       \prod_{i=0}^{k-2}(H_i-H_{i+2})
\]
by linear combinations of these insertions. The first product kills stays and the second kills reversals. Every surviving path is \(j_i=j+\sigma i\) with \(\sigma=\pm1\), since each step changes degree by at most one.

Distribute another \(k\) blanks at positions \(i_1,\ldots,i_k\) chosen with repetition from \(0,\ldots,k\). Their multiplier on this path is
\[
           h_j^k \exp(-ta\textstyle\sum i_\ell^2)\,
           Z_{j,\sigma}^{\sum i_\ell},\qquad
           Z_{j,\sigma}=\exp[-t\sigma(2aj+b)].
\]
The middle factor is removed at cost at most \(e^{ta k^3}\). All powers from zero through \(k^2\) occur. Hence we can insert \(h_j^k P(Z_{j,\sigma})\), where
\[
          P(Z)=\prod_{\ell=1}^{M}\prod_{\tau=\pm1}
             \frac{Z-Z_{\ell,\tau}}{Z_{0,+}-Z_{\ell,\tau}}.
\]
The coefficient sum is at most \(e^{O(M)}\) since the ratio \((1+Z_{\ell,\tau})/|Z_{0,+}-Z_{\ell,\tau}|\) is uniformly bounded. The constructed operator \(U\) annihilates degrees \(1,\ldots,M\). On \(1\) only the increasing path survives and \(P(Z_{0,+})=1\).

In fact \(\|U1\|_2\ge e^{-O(k^3)}\). All the baseline heat factors and each absolute difference along this path are at least \(c e^{-C k^2}\), and there are \(O(k)\) of them. The remaining vector is the degree-\(k\) projection of \(z^k\), because attaining degree \(k\) forces the increasing path. Its norm is at least \(e^{-O(k)}\) by the leading coefficient bound for the degree-\(k\) projection kernel and the kernel's norm \(\sqrt{\dim E^{(k)}}\), where \(E^{(k)}\) is that harmonic space.

For sufficiently large \(M\), \(2k\le M\). Then \(U^*U1\) has degree at most \(2k\) and is orthogonal to every degree from 1 through \(M\). Thus \(U^*U/\|U1\|_2^2\) is the desired filter. For bounded smaller \(M\) use the filter for a larger fixed \(M\). All terms have the same number of heat steps by homogeneity of both blank insertions. On the full product every other factor therefore experiences a common power of its heat, and composing one filter per factor proves the lemma. Expanding \(z\) and blanks in the finite readout multiplies costs only by \(e^{O(k)}\).

**Local recovery.** Take real orthonormal axes \(\phi_p\) in every block \(0\le j_i\le m\). For an axis in the smaller box through \(s\le m\), (H3) gives \(\phi_p=W_p1\) with \(W_p\) a linear combination of length \(O(s)\) words of cost \(e^{O(1+s^3)}\). We may use unit coordinate increments along a path in (H3), since only this order bound matters. Let \(D\) be the filter for \(M=Cm\) with \(C\) large enough to include all degrees reached by \(W_q^*\phi_p\). Then
\[
                         D W_q^* W_p1=\delta_{qp}1 .
\]
The exterior heat steps of \(D\) prevent coincident letters. For \(q\) through \(s\), the test \(DW_q^*\) has propagation length \(O(\sqrt m+s)\) independently of \(p\).

Use these same coefficient lists in the discrete readout, writing tildes for its operators. Reversal across a blank calculates the squared residual norm entirely by word probabilities of lengths \(O(m)\). The continuum residual vanishes. Thus
\[
 \|\widetilde D\,\widetilde W_q^*\widetilde W_p1-\delta_{qp}1\|_{L^2(\pi)}
       \le \exp[-L/2+O(1+m^3)] .                                \tag{H4}
\]

The common row at a site \(y\) consists of \((\widetilde W_p1)(y)\) for the full box. Its norm is bounded by \(e^{O(m^3)}\). The coefficient row at \(x\) of \(\widetilde D\,\widetilde W_q^*\) is supported within \(O(\sqrt m+s)\) jumps. It has absolute sum at most \(e^{O(m^3)}\) and each entry is at most \(e^{O(m^3)}\pi_y/\pi_x\) in modulus, by domination of each likelihood path by the corresponding transition power and stationarity. With \(H=\min(N,L^{1/3})\), \(m\le cH\) ensures that all required lengths are available. Summing squared (H4) over the polynomially many entries gives exactly the hypothesis (J3) of [the local rank argument, §§2–5](jump-review.md).

Here the nested coordinate dimensions through \(s\) are asymptotic to \((\prod_iD_i)s^d\), so differences at consecutive geometric scales also have order \(s^d\). Thus the same local rank and determinant argument yields both (J1) and (J2) with \(r=d\). For the constant lower bound \(A\ge1\), use any nonconstant eigenletter at lags one and two. This proves HJ with the cited upper bound. In particular, even if only the alphabet law is specified, **exact agreement of a stationary reversible hidden model with bounded jumps forces \(n\ge d+1\)** for these products. The proof supplies its own test combinations from the observed word law and never matches hidden sites to continuum points.
