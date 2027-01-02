# How many observations does local rank actually need?

The original dimension problem concerns a single smooth stationary heat sensor on a closed connected manifold, with the sequence \(h_j\) below separating points. [F5–F6](finiteband.md) put the threshold for recognizing dimension four between ten and thirty observations, allowing all positive integer gaps. Here is one reason the two bounds have been difficult to reconcile. **Thirty is sharp for the whole collection of integrated polynomials in the gradient iterates and all their pairings, even on unweighted manifolds with separating sensors.** This collection is extracted from the observed moments. The obstruction is specifically about that extraction. It does not assert that the full positive-gap moments agree through order twenty-nine.

SO2–SO3 show that the obstruction survives any finite list of additional word probabilities at arbitrary orders. SO4 gives a separate obstruction for determinant tests across the whole gradient algebra. SO5–SO6 use infinite spectral data differently and lower the upper bound to twenty-six readings for all infinite-band separating sensors on flat tori and their finite free quotients.

## SO1. The entire first-gradient table

Use normalized volume, \(L=-\Delta\ge0\), and put
\[
 h_0=p,\qquad h_{j+1}=\Gamma(p,h_j),\qquad
 B_{ij}=\Gamma(h_i,h_j),\qquad
 \Gamma(f,g)=\langle df,dg\rangle.
\]
The weights of \(h_j,B_{ij}\) are \(j+1,i+j+2\), respectively. Use the total weight on monomials. In particular \(B_{0j}=h_{j+1}\). Write \(\mathcal T_q\) for the integrals of **all** polynomials of weight at most \(q\) in these functions. The number of scalar entries is finite at fixed \(q\), taking the monomial basis. These quantities are available from ordinary data through order \(q\), by the double commutator and spectral slot inversion of F5. No powers of \(p\) at a coincident tick have to be observed.

**Sharp local theorem.** For any integer \(d\ge1\) and \(n=d+1\), the threshold for deciding whether \(\dim X\ge n\) from the tables \(\mathcal T_q\), within the gradient-iterate separating class, is
\[
                              q=n(n+1).
\]
More precisely, through order \(n(n+1)-1\), one can choose an unweighted flat \(d\)-torus and an unweighted smooth \((d+1)\)-torus with identical tables and separating trigonometric sensors. The second metric can be arbitrarily close to the flat product and the second sensor arbitrarily close to the lift of the first. At order \(n(n+1)\) their tables differ. The proof works at a fixed positive heat step. In particular it gives the claimed twenty-nine-order agreement when \(d=4\).

The upper bound is the integrated Gram determinant in F5 for \(h_0,\ldots,h_{n-1}\). For clarity, if the rank of a consecutive initial list ever fails to increase before full rank, take a constant-rank patch on which the next entry is a function of an independent sublist of the preceding ones. The derivation \(\Gamma(p,\cdot)\) then preserves dependence on those same local coordinates, contradicting separation along the local fibers. The determinant is nonnegative and positive on an open set if and only if the rank reaches \(n\).

### Independence before the threshold

Keep \(p\) and the \(B_{ij}\), \(i\le j\), as the formal variables, eliminating \(h_{j+1}\). At a point in Euclidean \(d\)-space one can prescribe the value of \(p\) and arbitrarily many covectors \(v_j=dh_j\) independently, provided \(v_0\ne0\). The first derivative is \(v_0=dp\). For \(j\ge1\) the highest derivative in \(dh_j\) is
\[
              2D^{j+1}p\big((\nabla p)^{\otimes j},\,\cdot\,\big),
\]
with all other terms using jets already chosen. This follows by differentiating the recurrence, beginning at \(d|\nabla p|^2\). The contraction of a symmetric \((j+1)\)-tensor with \(j\) copies of a nonzero vector is onto the covectors, as seen in a frame with first axis parallel to that vector. This proves the assertion by induction.

Consequently the \(B_{ij}\) at one point range over Gram matrices of arbitrary lists of covectors with the first covector nonzero. The claim below concerns the least possible weight of any polynomial relation among these entries.

Every \((d+1)\)-minor has weight at least twice the sum of the \(n\) smallest distinct positive indices counted from one, namely \(n(n+1)\). In fact, as proved next, below this threshold all distinct monomials in \(p,B_{ij}\) give linearly independent polynomial functions of the allowable jets. In particular **there are no hidden lower-degree linear combinations** to remove before performing the moment matching.

### A direct low-weight argument

Give \(v_j\) multidegree one in its own index. A proposed polynomial relation among the pairings separates by multidegrees by independently rescaling the vectors, and powers of \(p\) separate independently. In one multidegree, let the positive multiplicities be \(m_i\), with total \(2b\). If some sublist of at most \(d\) indices carries at least \(2b-1\) occurrences, freedom of their ordinary Gram entries and the projection of the possible last vector already implies independence. The general argument uses a slightly stronger criterion.

Order the multiplicities in nonincreasing order. Let \(r\) be the number of indices of multiplicity at least two and \(s\) the number of singletons. If \(r+\lfloor s/2\rfloor\le d\), first prescribe the \(r\) repeated vectors independent, with their Gram matrix varying in the open positive definite cone. For each singleton its inner products with those \(r\) vectors can be prescribed freely. The remaining orthogonal components of the singletons live in dimension \(d-r\). Expand the polynomial in their pairings using the orthogonal decomposition. Each term involving a specified matching of the singletons uses each singleton at most once. Distinct matchings at the same size are independent as multilinear functions of the orthogonal components. To see this, isolate the relevant subset by rescaling, then assign different orthonormal basis vectors to its pairs. All competing matchings vanish. There are enough directions since at most \(\lfloor s/2\rfloor\) are needed. Descend from largest matching size. Its coefficient is precisely the polynomial in the repeated Gram entries and repeated-to-singleton pairings from the original terms with that matching, since using the parallel part in any other pair lowers the matching size. The free choices force every such coefficient to vanish. Continuing gives independence of the original monomials.

Otherwise \(r+\lfloor s/2\rfloor\ge n\). The least possible weight for these multiplicities is bounded below by assigning the repeated vectors twice each to the smallest \(r\) indices counted from one and the singletons once to the next \(s\). If \(r\ge n\) this is already at least \(n(n+1)\). If \(r=n-a<n\), then \(s\ge2a\) and the lower bound is
\[
          r(r+1)+\sum_{j=r+1}^{r+2a}j=n(n+1)+a^2 .
\]
This proves the needed low-weight independence directly.

### Matching the integrated tables while changing dimension

List all the distinct nonconstant monomials of weight through \(n(n+1)-1\) after the elimination as \(F_1,\ldots,F_b\). By the independence just proved, their evaluation vectors together with the constant have full span on allowable jets, even restricting \(0<p<1\). Choose \(b+1\) jets giving an invertible evaluation matrix and prescribe them at distinct points of a flat \(d\)-torus. Smooth local bump interpolation with sufficiently small supports keeps \(0<p<1\). The invertible matrix persists under a sufficiently accurate finite Fourier approximation in all the finitely many derivatives used. By the same finite-band jet avoidance as in [I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md), one may also choose the reference trigonometric sensor \(p\) to separate by its gradient iterates. Thus \(1,F_1,\ldots,F_b\) are linearly independent as functions on the reference and the covariance matrix of the \(F_i\)'s is positive definite by full support.

On \(Y=X\times S^1\) use the family of smooth unweighted metrics
\[
      g_c=g_X+\rho_c(x)^2\,d\theta^2,\qquad
      \rho_c=1+\sum_{i=1}^b c_i\left(F_i-\int_X F_i\right)
\]
for \(c\) in a small open ball about zero. The integral of \(\rho_c\) on \(X\) is one. For the lifted sensor \(p(x)\), all the pointwise generated gradient expressions are unchanged by this warping. Normalized integration simply replaces the reference measure by \(\rho_c\) times that measure. Hence the derivative at \(c=0\) of the \(b\) table discrepancies is exactly the positive definite covariance matrix above. By the implicit function theorem, for any sensor \(q\) sufficiently close to the lift in a sufficiently high \(C^k\) norm there is a nearby \(c(q)\) making all \(b\) discrepancies zero. The implicit function theorem can equally be applied with \(q\) varying in a fixed finite-dimensional trigonometric band containing the lift.

Choose such a band on \(Y\) sufficiently large to supply arbitrary jets at two distinct points through order \(2(d+1)+b\). The ordinary Fourier band has this uniform property by the divided-difference argument of I2 in the fixed flat background. The metric enters only the smooth recurrence from those jets. The parameter avoidance proof of [J2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md) then gives, in this finite-dimensional band, sensors separating **simultaneously** for every \(c\) in the small ball. Indeed paired noncritical evaluations of the iterates through that order have onto derivative in the independent sensor jets, with more equations than the two points and metric parameters. At two critical points the avoidance conditions on \(dq(x),dq(y),q(x)-q(y)\) are independent of the metric. A countable chart exhaustion and finite-dimensional Sard argument give the simultaneous generic choice arbitrarily close to the lift. Apply the implicit solution to that very sensor. This proves the theorem with smooth positive metrics on both sides. The analytic trigonometric expressions for \(\rho_c\) also make both metrics real analytic.

The mechanism is exact. Changing the radius of an unseen circle initially supplies independent changes of integration weights without changing any pointwise first-gradient table entry. A small perturbation of the sensor then makes the circle visible, and the independent radii coefficients compensate all the finitely many moment discrepancies. No finite-order agreement of the heat propagators themselves is used.


## SO2. No finite list of actual probabilities works, even at a generic fixed reference

The distinction between number of readings and number of scalar probabilities is essential. The next obstruction concerns the original positive-gap probabilities themselves, at **unrestricted** orders.

**Finite-list theorem.** Fix a flat \(d\)-torus \(X\) of positive dimension, a positive heat step and \(Y=X\times S^1\) with its fixed flat product metric. For a residual set of smooth sensors \(p:X\to(0,1)\), simultaneously for **every finite set** of finite words with positive integer gaps, there is a smooth separating sensor \(q\) on \(Y\) agreeing exactly on those probabilities. The sensor \(q\) can be chosen trigonometric and arbitrarily close to the lift of \(p\) in any prescribed finite smooth norms. The reference sensors also separate. In fact any fixed finite list can be matched with both sensors trigonometric. The same statements hold for any prescribed countable set of allowed positive real gaps, and the fixed-list statement holds for arbitrary positive real gaps.

Thus even at a single generic reference there is no finite certificate of dimension among smooth heat sources using individual word probabilities at fixed tick, regardless of the number of readings per test. This includes a finite list chosen *after* seeing the reference and any terminating adaptive test using exact integer-gap answers. It is consistent with [J](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md) and F5. Those finite orders can require infinitely many different gaps. It is also consistent with F1–F4, since the residual reference here is not of finite spectral type and the trigonometric fixed-list examples depend on the list.

### Differential independence of finite lists

By expanding minus signs and marginalizing blanks, it suffices to treat all-plus moment entries \(m_w(p)\) indexed by the number of readings \(j\ge1\) and the ordered positive gaps \(w=(t_1,\ldots,t_{j-1})\). Remove repetitions and identify reversal pairs by stationarity and reversibility. For every remaining finite list the map
\[
                         p\longmapsto(m_w(p))_w
\]
has surjective derivative on an open dense set of smooth sensors. We prove this on any flat torus by using a single primitive frequency direction. Absorb its squared frequency into the gap times. In that direction write the sensor as a real trigonometric polynomial with coefficients \(c_n\). Its moment expansion is
\[
 \sum_{\sum n_i=0}\prod_{i=1}^j c_{n_i}
          \exp\!\left[-\sum_{a=1}^{j-1} t_a(n_1+\cdots+n_a)^2\right].
                                                       \tag{SO1}
\]
Only finite sums are needed to exhibit a nonzero derivative minor.

At a fixed order \(j\ge2\) define the quadratic form
\[
           Q_{w,\pi}(v)=\sum_{a=1}^{j-1}t_a
                        (v_{\pi(1)}+\cdots+v_{\pi(a)})^2
\]
on the charge hyperplane \(\sum v_i=0\). Forms belonging to different retained gap patterns are distinct even after permuting the indices. Indeed their values at \(e_i-e_k\) are exactly the pairwise distances of the labeled observation positions on the time line, with labeling determined by the permutation. A finite set of distinct real points with these distances is unique up to translation and reversal. The farthest pair are the endpoints and the distances to one endpoint locate the rest. Equal forms would therefore give an omitted duplication.

Choose positive integers \(v_1,\ldots,v_{j-1}\), put \(v_j=-\sum_{i<j}v_i\), and impose two generic conditions. All distinct forms just considered take different values at \(v\). Also no nontrivial integer linear combination of the positive \(v_i\)'s with sum of absolute coefficients at most \(2J+2\) vanishes, where \(J\) is the largest order in the whole list. These exclude finitely many proper polynomial zero sets and an integer point in the positive orthant remains, by polynomial density of that grid. Consequently the functions of a positive integer \(a\)
\[
                  E_w(a)=\sum_{\pi\in S_j}\exp(-a^2 Q_{w,\pi}(v))
\]
are linearly independent on every unbounded subset. They are finite exponential sums with disjoint exponent lists across \(w\), and the lowest remaining exponent dominates on any such subset. Thus one can successively choose as many evaluation columns \((E_w(a))_w\) as there are patterns of order \(j\), giving an invertible square matrix. At every choice \(a\) can be as large as desired. Use a separate \(v\) for each order.

For each chosen column put the positive frequencies \(av_1,\ldots,av_{j-1}\) into a background cosine polynomial, with nonzero coefficients, and reserve the direction \(\cos(a|v_j|\theta)\) for differentiating the moments. For \(j=2\) the background and reserved direction coincide as intended. Across **all** the columns of all orders take each successive scale \(a\) larger than \((2J+2)\) times the largest previous absolute frequency. This rule does not affect the invertibility choices. Include the constant direction for a one-reading row if needed.

For a derivative using a reserved direction, the signed sum of the other background frequencies must balance its frequency. Contributions from different columns must balance column by column. Indeed a nonzero net contribution from the largest unbalanced column is at least its scale, too large for all earlier letters together. Inside the reserved column, balancing the reserved frequency requires each positive frequency at least once, all with the required net sign, by the short linear independence condition. Therefore a column of order \(j\) gives zero on every row of smaller order. At order \(j\) it gives exactly the evaluation column above times a nonzero constant, since all slots are now accounted for, and simultaneous reversal of all frequency signs gives the same exponential. This also covers \(j=2\) directly by the covariance formula. The one-reading constant column is nonzero in its own row. The derivative minor is block triangular with invertible diagonal blocks. A common small amplitude and constant interior baseline enforce \(0<p<1\) without changing the argument.

The selected minor is a continuous polynomial functional of the sensor. It is nonzero at the witness just constructed, so the line to that witness from any other sensor gives arbitrarily close nonzero values. This proves open density, with finitely many fixed trigonometric perturbation directions for each list.

### Restoring separation after the dimension change

Take the countable intersection of these open dense sets for all finite integer-gap lists, and intersect with the residual separating sensors of J2. At any such \(p\), fix the finite list of interest. On the product the lifted sensor \(p_0\) has the same moments and the derivative minor in the lifted directions is unchanged. Denote the span of those directions by \(E\). Writing the desired data vector as \(b\) and the moment map on \(Y\) as \(\Phi\), the implicit function theorem gives small corrections in \(E\) solving
\[
                         \Phi(q+e(q))=b
\]
near the lift. Since \(E\) consists of trigonometric polynomials, one can first take a trigonometric approximation of the lift and correct it to get a trigonometric solution \(q_0\) with the same invertible derivative minor. It remains to show that the constrained level set contains separating sensors. Mere ambient genericity is insufficient for this last step.

At \(q_0\) each derivative of a moment is integration against a smooth density. This follows either by differentiating the joint heat kernel formula in one letter at a time or by smooth multiplication and the positive heat gaps. Hence at a pair of distinct points, the list of moment derivatives together with any two finite jets is independent since no combination of smooth densities can equal a nonzero distribution supported on two points. The same holds for the single-point jets of twice the order plus one used in the divided-difference argument of I2. By trigonometric density in smooth norms, a sufficiently high finite band already realizes all these simultaneous prescriptions uniformly over distinct pairs. Explicitly, near the diagonal replace the two sets of jets by their confluent divided differences in a moving local frame, exactly as in I2, leaving the finitely many integral rows unchanged. The limiting rows are independent derivatives at the common point together with the independent smooth densities. Compactness over the frames and the pairs gives one band, and the rank condition persists for all sufficiently close sensors in this band by the same compactness.

On the local finite-dimensional level manifold \(\Phi=b\) in that band, the tangent space thus maps onto the two independent sensor jets through order \(2\dim Y\). The parameter avoidance proof of J2 applies **inside the level manifold**. For a distinct pair containing a noncritical point the differences of \(h_0,\ldots,h_{2\dim Y}\) have surjective derivative in the allowed jets. At pairs of critical points use the two differentials and the value difference instead. The dimension count excludes all these pairs for a generic nearby point of the level manifold. It gives the required separating trigonometric \(q\) arbitrarily close to the lifted reference.

For a fixed finite list the reference can itself be chosen trigonometric by enlarging the initial witness band to ensure two-point jet interpolation on \(X\) and choosing a separating sensor inside the open nonzero-minor set. This completes the theorem.


## SO3. The two obstructions hold simultaneously

There is a stronger joint statement. For a residual set of smooth separating sensors \(p\) on a fixed flat \(d\)-torus, and **any finite list of positive-gap word probabilities at any orders**, there is a single unweighted smooth \((d+1)\)-torus with a separating trigonometric sensor satisfying both

* equality of all the specified word probabilities,
* equality of the entire first-gradient table \(\mathcal T_{(d+1)(d+2)-1}\).

The higher-dimensional metric may be chosen real analytic and arbitrarily close to the product, with sensor arbitrarily close to the lift in prescribed finite smooth norms. As in SO2, gaps come from a fixed countable positive set for the residual assertion. For any one finite list of positive real gaps one may take the reference trigonometric too. In particular **adding any finite number of actual heat tests to the entire local table through weight twenty-nine still cannot recognize dimension four**. This rules out repairing the local table by finitely many extra word probabilities. It does not rule out a smaller order with unrestricted gap sequences.

### A joint derivative witness

Use the notation \(F_i\) from SO1, with the coordinates \(h_{j+1}\) eliminated as \(B_{0j}\). For the heat tests include all needed sublists, and use **centered** moments of order at least two. The mean is already in the local table. Centering is an invertible triangular change among these moments and the mean, so it suffices to match these. For the heat part choose a low-frequency trigonometric witness \(p_0\) with invertible derivative in fixed trigonometric directions \(e_1,\ldots,e_a\) for the centered moments. SO2 supplies it by exactly the same column construction, using nonzero frequencies and omitting the mean column.

Choose a mean-zero trigonometric polynomial \(P\) on the same torus such that the monomial evaluations \(1,F_1(P),\ldots,F_b(P)\) are independent as functions, as in SO1. Subtracting the mean preserves independence since the list is closed under reducing the explicit power of \(p\). Take a fixed sufficiently small nonzero \(\delta\) and set
\[
                  p_N(x)=p_0(x)+\delta P(Nx)
\]
for positive integers \(N\), with values strictly in \((0,1)\). We will exhibit one sufficiently large **finite** \(N\) at which the joint derivative is invertible. The step size will never be changed.

For \(F_i=p^{b_i}\prod B_{rs}^{m_{irs}}\), put \(D_i=2\sum_{r,s}(r+s+1)m_{irs}\). Derivatives on the fast component of \(p_N\) give
\[
  N^{-D_i}F_i(p_N)(x)=
   (p_0(x)+\delta P(Nx))^{b_i}
       \prod B_{rs}(\delta P)(Nx)^{m_{irs}}+O(N^{-1}).
\]
The same bounded expansion is valid after differentiating in any of the low directions \(e_j\). Indeed \(h_j\) for \(j\ge1\) is a differential polynomial with total derivative degree \(2j\) and no undifferentiated sensor factors. The product rule then gives the stated degrees for \(B_{rs}\).

Replace \(Nx\) in the leading expression by an independent variable \(y\), and average over \(x\) to obtain \(U_i(y)\). The list \(1,U_1,\ldots,U_b\) remains independent by triangularity in the explicit powers of \(P\), since the leading coefficients are nonzero. Let \(a_j(y)=U_j(y)-\int U_j\) be the centered versions. Use the family of metrics
\[
          g_c=g_X+\Big(1+\sum_{j=1}^b c_j a_j(Nx)\Big)^2d\theta^2 .
\]
On lifts the local entries change only by integration weights. Thus the \(c\)-derivative of the scaled local table tends to the positive definite covariance matrix of the \(U_i\)'s. Indeed all leading terms are fixed finite two-variable trigonometric polynomials evaluated at \((x,Nx)\), whose integrals equal their independent averages for every sufficiently large \(N\) by the Fourier expansion. The low-direction derivative of the scaled table stays bounded.

### The positive gaps remove the fast modes in the centered heat derivative

On the fiber-constant functions the warped Laplacian is the base Laplacian with density \(\rho=1+\sum c_j a_j(Nx)\). Consider one variation \(\rho=1+\tau a(Nx)\) with \(\int a=0\). The derivative of \(L\) at zero is \(-\nabla a(Nx)\cdot\nabla\), where the gradient of \(a(Nx)\) includes the factor \(N\). For a Fourier input \(e^{ikx}\) the derivative of its heat evolution at time \(t>0\) has coefficient at \(k+Nm\)
\[
   -\langle Nm,k\rangle\, a_m
      \int_0^t \exp[-(t-s)|k+Nm|^2-s|k|^2]\,ds .          \tag{SO2}
\]
This follows by differentiating the heat equation at \(\tau=0\) and solving each forced scalar equation. Here the norm and pairing use the fixed base dual metric.

Take \(k=k_0+Nl\) with \(k_0,l,m\) fixed. If \(l=0\), the coefficient tends to zero since \(m\ne0\) and the integral is \(O(N^{-2})\). If \(l\ne0\) and \(l+m\ne0\) it tends to zero by exponential decay. If \(l\ne0\) and \(l+m=0\), it tends to \(a_{-l}e^{-t|k_0|^2}\), since the ratio of the prefactor without \(a_m\) to \(|k|^2-|k_0|^2\) tends to one. The unperturbed heat at that gap retains just \(l=0\).

It follows that on every fixed finite two-variable input the heat calculation on \((x,Nx)\) tends to base heat combined with averaging the fast variable, and its first variation tends to base heat combined with averaging against \(a(y)\,dy\). These statements apply successively to the entire finite word. At the unperturbed point a word and its derivative involve only a fixed finite collection of pairs \((k_0,l)\) since exactly one differentiated slot is used and all other operations are finite Fourier multiplications or diagonal heat steps. The outer probability integral has the same averaging and first variation directly. This justifies the joint limit without any interchange involving an unbounded family of words.

Every observation is separated from the next by a positive gap. Thus the limiting effect of the fast density perturbation in a raw word is precisely to replace the effective sensor \(p_0\) by \(p_0+\tau\delta\int aP\) to first order. The same constant occurs in the derivative of its mean, so the derivative of every **centered** heat moment tends to zero in the fast density directions. The derivative in each low sensor direction tends to the corresponding derivative at \(p_0\). Therefore the full Jacobian, with local rows scaled as above and variables ordered as warp coefficients followed by low sensor directions, has diagonal blocks tending to invertible matrices, bounded upper right block and lower left block tending to zero. It is invertible for sufficiently large finite \(N\).

### Exact matching and separation

Fix that \(N\) and its directions. At the product metric and a lifted sensor, the joint derivative minor in these directions is a continuous polynomial functional of the reference sensor. The local rows are differential polynomials. In the heat rows, differentiation of a fixed heat operator in a fixed metric direction is linear on smooth vectors, as also seen by the differentiated heat equation. Hence this minor is nonzero on an open dense set of reference sensors by the line argument of SO2. Intersect over the countably many lists and with the separating condition. For the fixed-list version use finite-band approximation and jet avoidance as before.

At any such reference the lift solves the joint constraints exactly. Approximate it by trigonometric polynomials and correct in the fixed warp and sensor directions using the implicit function theorem. This gives a trigonometric solution with the same nonzero derivative minor, arbitrarily close to the starting pair. The corrections now give an actual local level manifold in a sufficiently large product of metric parameter space and sensor band.

For completeness, the following dimension argument keeps separation under these joint constraints. Let \(r\) be the number of independent scalar constraints, and \(D=d+1\). For fixed metric parameter the sensor derivatives of every constraint are integrations against smooth densities, by integration by parts for the local polynomials and smoothness of the heat slots. The **joint** independent differential rows together with two sensor jets are still independent. Testing in sensor directions forces any putative combination of point-jet distributions equal to a smooth density to vanish, after which joint independence applies. As in SO2, the divided-difference compactification allows one finite sensor band and one neighborhood for this assertion. In particular the two raw first jets of the sensor vary freely along the level manifold. This excludes pairs of distinct critical points with equal values by the count of \(2D+1\) equations.

For a pair with a noncritical point, the unrestricted sensor directions with the metric held fixed vary the differences of iterates through order \(2D+r\) surjectively, using the independent two jets of that order in a sufficiently large band. Restricting those directions to the kernel of the constraint derivative loses at most \(r\) ranks. At least \(2D+1\) independent equations remain on the tangent space of the level manifold. Locally select that many rows and use the parameter avoidance argument of J2 on a countable chart exhaustion of the distinct pairs. Thus separating sensors are generic on the local level manifold, whether or not the metric parameters actually vary in those tangent directions. This proves the simultaneous exact assertion. The high-frequency construction was used only for a nonzero derivative at one finite witness. It did not replace any of the final equalities by asymptotic ones.


## SO4. Thirty is also sharp for every mixed Gram determinant from the full gradient algebra

There is an independent obstruction to choosing cheaper coordinates. Allow expressions from a single \(p\), constants, linear combinations, arbitrary products and \(\Gamma\). Use the usual additive costs under products and \(\Gamma\), maximum under sums, zero for constants and one for \(p\). At a point take **any** two lists of length \(n\), possibly different, and the mixed determinant
\[
                  \det[\Gamma(f_i,g_j)]_{1\le i,j\le n} .
\]
Its cost is the sum of both lists' costs. The obstruction also applies when one takes sums of such tests, integrates them, multiplies by additional weights of nonnegative cost, or uses open-patch nonvanishing in place of integration.

**Sharp determinant theorem.** For every \(n\ge2\) there is a real analytic Riemannian \(n\)-sphere with a real analytic separating sensor such that **every** such mixed determinant of cost less than \(n(n+1)\) vanishes identically. Moreover the first \(k\) cost levels collectively have differential rank at most \(k\), for all \(k\), with equality on a dense open set up to \(n\). Thus the extra trees available from the full gradient algebra cannot improve the universal cost of the Gram determinant method. This statement is about rank tests by determinants at the indicated formal costs, not arbitrary manipulations of the measured heat law.

**Construction.** Write the round unit sphere as \((u,y)\in\mathbb R\times\mathbb R^n\) with \(s=1-u^2=|y|^2\), and put \(y=\sqrt s\,\omega\) off the two poles. Take \(b(u)=(1,u,\ldots,u^{n-1})\). Let \(V_0\) be the round gradient of \(u\) and replace the round inverse metric by
\[
                  g^{-1}=g_0^{-1}
                        +\delta (b(u)\cdot y)\,V_0\otimes V_0 ,
\]
with a sufficiently small fixed nonzero real \(\delta\). This is globally analytic and positive definite by compactness, including at the poles. Use the height \(u\) as sensor, scaled affinely into the open probability interval. This scaling and its inverse preserve the cost filtration. On the open cylinder the inverse metric is
\[
              a(u,\omega)\partial_u^2+s^{-1}g_{S^{n-1}}^{-1},
       \qquad a=s+c(u)\cdot\omega,\qquad c(u)=\delta s^{5/2}b(u).
\]
Here \(\partial_u^2\) denotes the symmetric tensor, since \(V_0=s\partial_u\) there. Thus \(h_1=a\), \(h_{j+1}=a\partial_u h_j\). The list \(h_0,\ldots,h_m\) is smoothly equivalent on this patch to \(u,a,\partial_u a,\ldots,\partial_u^{m-1}a\) by a triangular transformation with nonzero diagonal. The derivatives of \(c\) through order \(n-1\) form a basis at every interior \(u\), by the polynomial Wronskian and the nonvanishing common factor. Hence \(h_0,\ldots,h_n\) separate all interior points. Height already distinguishes the poles. Up to \(m=n\), the first \(m\) entries have differential rank \(m\) off the proper set where the first \(m-1\) coefficient vectors become dependent after projection to \(\omega^\perp\). This is a dense open condition.

Put \(a_i=\partial_u^i a,\ s_i=\partial_u^i s,\ c_i=\partial_u^i c\). The pairings are
\[
 \Gamma(u,u)=a,\qquad \Gamma(u,a_i)=a a_{i+1},
 \qquad
 \Gamma(a_i,a_j)=a a_{i+1}a_{j+1}
       +s^{-1}\big(c_i\cdot c_j-(a_i-s_i)(a_j-s_j)\big).
\]
Consequently every expression of cost at most \(k\ge1\) is a smooth function of just
\[
                           u,a_0,\ldots,a_{k-2}
\]
on that patch, with the list after \(u\) empty for \(k=1\). Indeed products require the union of the existing lists, and pairing two nonconstant expressions requires at most one additional derivative level by the chain rule and the displayed formulas. Pairing with a constant gives zero. This even holds with arbitrary smooth superposition allowed at the maximum input cost on the patch.

For an independent \(n\)-tuple the sorted costs must therefore satisfy \(w_i\ge i\) for all \(i\). Both lists of a nonzero mixed Gram determinant must be independent. Their combined cost is at least \(2\sum_{i=1}^ni=n(n+1)\). The lower-cost determinants vanish on the entire open cylinder and hence everywhere. The original list \(h_0,\ldots,h_{n-1}\) realizes equality by the rank computation above.

For \(n=5\) the first extra branch beyond the chain, \(W=\Gamma(h_1,h_1)\) of cost four, is already a function of \(h_0,h_1,h_2\) on the cylinder. Thus replacing \(h_4\) by this branch does not create the fifth direction at cost twenty-eight. This is a genuine separating analytic example, with a strictly positive fixed metric at every stage.


## SO5. A different upper test using two spectral endpoints

The preceding obstructions leave open the use of infinitely many gap choices at bounded reading order. There is a reduction from thirty to **twenty-two** under an explicit high-frequency condition, with no arithmetic grading or separate access to probe components as multipliers.

Fix a target \(d\), and let \(H=(h_0,\ldots,h_{d-1})\), \(B=(\Gamma(h_i,h_j))_{0\le i,j<d}\), \(b=\det B\), \(C=\operatorname{adj} B\). On covectors put
\[
 N_x(\xi,\xi)= b(x)|\xi|^2-\sum_{i,j}C_{ij}(x)
              \langle \xi,dh_i\rangle\langle\xi,dh_j\rangle .
\]
This is the Gram determinant of the \(d+1\) covectors \(dh_i,\xi\). It is smooth and positive semidefinite, and vanishes identically in every dimension at most \(d\). The following formally self-adjoint real operator has exactly this principal symbol:
\[
 A_H=\tfrac12(M_b L+L M_b)
     +\tfrac14\sum_{i,j}[L,M_{h_i}] M_{C_{ij}}[L,M_{h_j}].
                                                       \tag{SO3}
\]
Indeed \([L,M_h]\) has leading term \(-2\nabla h\cdot\nabla\) and is skew adjoint. Subtracting \(-\operatorname{div}(N\,d\,\cdot\,)\), with divergence for the stationary smooth density, leaves a real formally self-adjoint operator of order at most one. Its first-order part is therefore zero by adjunction. Thus
\[
       \langle v,A_Hv\rangle
        =\int N(d\bar v,dv)\,d\mu+\int a|v|^2\,d\mu,
                     \qquad a=A_H1\in C^\infty .
\]
Only the existence of this bounded zeroth-order term is used. Its multiplier need not be available as data.

Let \(p_\lambda=P_\lambda p\) be an individual **whole** energy component, with no simplicity assumption. The data determine
\[
             \sup_{\lambda>0,\ p_\lambda\ne0}
               \frac{\langle p_\lambda,A_H p_\lambda\rangle}
                    {\|p_\lambda\|^2}
                                                       \tag{SO4}
\]
at order \(d(d+1)+2\). In fact \(M_b\) costs \(d(d+1)\) and \(M_{C_{ij}}\) costs \(d(d+1)-(i+1)-(j+1)\). All terms in (SO3) therefore fit the same budget. The two endpoints cost one each, since they are just spectral projections of the sensor as vectors. The slot argument of F5 supplies even the unbounded generator powers between smooth vectors. Dimension at most \(d\) forces a finite supremum. In higher dimension it is infinite whenever the normalized normal derivative energies \(\int N(dp_\lambda,dp_\lambda)/\|p_\lambda\|^2\) are unbounded. In particular this holds if a subsequence has
\[
          \liminf
          \frac{\int N(dp_\lambda,dp_\lambda)}
               {\lambda\|p_\lambda\|^2}>0 .
                                                       \tag{SO5}
\]
All integrals use the stationary probability. This is a one-sided test against **any** lower-dimensional smooth competitor. Once (SO5) holds above dimension \(d\), the class with the original separation condition recognizes dimension \(d\) itself at order \(d(d+1)+2\), by also testing the integral of \(b\) at order \(d(d+1)\). For \(d=4\) the respective orders are twenty-two and twenty.

### Concrete flat criterion with no bound on ambient multiplicity

On a flat torus suppose the sensor has infinitely many visible shells on each of which the number of its nonzero Fourier coefficients is bounded by one common constant. There is no restriction on the remaining ambient modes. If
\[
                       \int N_x\,d\mu(x)>0
\]
as a quadratic form on the constant covectors, then (SO5) holds along a subsequence. More generally it suffices that some limiting cluster of visible directions with positive normalized mass is not in the kernel of this averaged form, since positive average ensures positivity on an open set.

To prove the criterion, normalize \(p_\lambda\) in \(L^2\) and pass to a subsequence on which the number of terms is fixed, coefficients converge, unit directions converge, and each pair of frequencies either has fixed difference or separates to infinity. Group the bounded-difference frequencies. Distinct groups have vanishing cross integrals against the smooth coefficients of \(N\), by Fourier decay after division by \(\lambda\). Within one group write the sum as \(e^{ikx}P_\lambda(x)\) with \(P_\lambda\) converging smoothly to a fixed trigonometric polynomial \(P\). Its contribution after division by \(\lambda\) tends to
\[
                       \int |P(x)|^2 N_x(\xi,\xi)\,d\mu(x),
\]
where \(\xi\) is the limiting direction. If the polynomial is nonzero and the direction has positive average, this is positive since a nonzero trigonometric polynomial cannot vanish on an open set. This proves the assertion. A simpler sufficient hypothesis is a sequence of single-axis visible shells in each of a spanning set of limiting directions. Full rank of \(H\) on a patch when \(\dim X>d\) then gives at least one positive direction.

The criterion does not presume a dense word span. For an explicit example in dimension five take a generic separating trigonometric polynomial on the square torus from I2 and permit only additional harmonics on the first coordinate axis, above that band. At a fixed point choose the initial gradients \(dh_0,\ldots,dh_3\) independent together with the first constant covector. This is an open nonempty jet condition by SO1. A sufficiently large ordinary band achieves it and the two-point interpolation of I2. Add an infinite smooth tail of sufficiently small norm on that axis and vary the original band coefficients generically, keeping the jet condition. The same two-point argument with the fixed tail gives separation. Each added shell is single-axis in the sensor, though the ambient multiplicities need not be bounded. The projected sensor functions themselves have at most one independent high-frequency direction. Every fixed-depth half-word span misses modes with sufficiently large transverse coordinate, because only the original finite band can change those four coordinates. Nevertheless (SO4) excludes every smooth source of dimension at most four.

This use of spectral endpoints is different from adding another formal gradient coordinate. In particular the table counterexamples in SO1–SO3 and the determinant obstruction in SO4 give no equality claim for (SO4).


## SO6. Twenty-six readings for every infinite-band separating probe on a flat torus

The high-frequency condition in SO5 can be removed by using three different lists. There is no bound on multiplicities or spectral sparsity.

**Theorem.** Suppose the generator is a flat torus Laplacian of arbitrary positive definite inverse metric and the smooth sensor has infinitely many nonzero spectral components. Assume its gradient iterates separate points. Then positive-gap observations through order **26** decide whether the dimension is four, among all such sources. In fact every such source of dimension at least five is distinguished from **every** smooth elliptic source of dimension at most four by these observations. The assertion is also valid on finite free isometric quotients of flat tori, using the lifted sensor in the proof.

Use the three four-entry lists obtained from \(h_0,\ldots,h_4\) by omitting \(h_j\), \(j=2,3,4\). Denote the tensors and operators from SO5 by \(N_j,A_j\) and put \(N_*=\sum N_j\), \(A_*=\sum A_j\). The largest total cost of a list is \(1+2+4+5=12\). Thus the normalized spectral endpoint statistic of \(A_*\) costs at most \(2\cdot12+2=26\). In dimension at most four the operator is bounded. We show in higher dimensions that there exist \(c>0,\lambda_0\) such that
\[
             \int N_*(d\bar v,dv)\ge c\lambda\|v\|^2
             \qquad(Lv=\lambda v,\ \lambda\ge\lambda_0).       \tag{SO6}
\]
Consequently the statistic diverges for every infinite-band sensor under the hypotheses. The distinction between four and smaller dimensions uses the original four-coordinate determinant of cost twenty.

### No constant direction can be invisible

The iterates through \(h_4\) have independent differentials on a dense open set. The rank-increase argument of SO1 applies inside every open set, since local separation is enough. It still applies to the lift from a finite quotient. On this regular set the common kernel of the three nonnegative \(N_j\) is precisely the span of \(dp,dh_1\), by independence of the five covectors.

Suppose a nonzero constant covector \(\xi\) satisfies \(N_x^*(\xi,\xi)=0\) for all \(x\), writing \(N_x^*=N_*(x)\). Take a local affine coordinate \(s\) with \(ds=\xi\). On some regular box \(ds,dp\) are independent. Otherwise \(p\) locally depends only on \(s\), implying the same for \(h_1\) since \(ds\) is constant, a contradiction. On the independent box \(dh_1\) lies in their span, so \(h_1=F(s,p)\) locally. Put \(t=\Gamma(s,p)\), \(V=\nabla p\cdot\nabla\). Because the Hessian of \(s\) vanishes,
\[
            Vp=F(s,p),\qquad Vs=t,\qquad
            Vt=\tfrac12\Gamma(s,h_1)
               =\tfrac12\big(|ds|^2 F_s+t F_p\big).
\]
Thus the whole chain of iterates consists locally of functions of just \(s,p,t\). This contradicts rank five. Every constant unit covector \(\xi\) therefore has an open set \(U_\xi\) on which \(N_*(\xi,\xi)\) is bounded below by a strictly positive constant.

### A uniform observation lemma for exact frequency shells

For a fixed Euclidean norm from a positive definite form on the frequency lattice and every nonempty open set \(U\) in the torus, there is \(c_U>0\) such that
\[
       \int_U |v|^2\ge c_U\|v\|^2
\]
for every trigonometric polynomial supported on **any one translated shell**
\[
                   \{k\in\mathbb Z^m:\ |k-y|=R\}
\]
with arbitrary real \(y\) and radius \(R\). The unshifted estimate for ordinary eigenfunctions is a familiar consequence of Schrödinger observability, for instance [Anantharaman–Macià, Theorem 4](https://arxiv.org/abs/1005.0296) in the standard metric. Here is a direct proof for the translated shells used in the induction.

Induct on \(m\), beginning with constants in dimension zero. Suppose unit vectors \(v_l\) violate the estimate. Bounded radii are impossible. Modulation by a single character reduces the centers to a bounded fundamental domain, and compactness in a fixed polynomial space would give a unit polynomial vanishing on an open set. Hence pass to \(R_l\to\infty\).

The probability measures on the unit sphere putting weights \(|\widehat v_l(k)|^2\) at the directions \((k-y_l)/R_l\) have a weak limit along a subsequence. Choose a point \(\xi\) in its support. We may replace the sequence by one still violating observation on a fixed smaller open set and with **all** these directions tending uniformly to \(\xi\). Indeed a smooth Fourier cutoff
\[
       B_l(k)=\chi((k-y_l)/R_l)
\]
to any fixed neighborhood of \(\xi\), equal to one near \(\xi\), retains norm bounded below along the subsequence. Its commutator with multiplication by a smooth function \(a\) is bounded in operator norm by
\[
       C_\chi R_l^{-1}\sum_{r\in\mathbb Z^m}|r|\,|\widehat a(r)|,
\]
by the Lipschitz estimate and the triangle inequality for shifted coefficient sequences. Use an \(a\) supported in \(U\) and one on the smaller set. The normalized cutoff sequence still has vanishing mass there. Taking shrinking cutoffs and a diagonal subsequence gives the assertion.

Put \(\Lambda=\{r\in\mathbb Z^m:\langle r,\xi\rangle=0\}\) in the dual metric. Its rank is less than \(m\). Split the polynomial into orthogonal groups according to cosets of \(\Lambda\). For any fixed displacement \(r\) between occupied frequencies, equality of their squared radii gives \(2\langle k-y_l,r\rangle+|r|^2=0\). A displacement recurring along the sequence must therefore belong to \(\Lambda\). For each fixed size bound, all displacements between different groups exceed that bound eventually. If \(a\) is now a nonnegative nonzero smooth cutoff in the smaller open set, the total cross terms in \(\int a|v_l|^2\) tend to zero by the absolute Fourier tail bound, since \(\sum_k|\widehat v_l(k)\widehat v_l(k+r)|\le1\).

Choose a fixed lattice basis for \(\Lambda\), with column matrix \(D\). A group in the coset of \(k_0\) has the form \(e^{ik_0x} w(D^\top x)\). Its frequencies in that basis lie on a translated shell in the smaller dimension, by orthogonal projection of \(y_l-k_0\) onto the real span of \(\Lambda\). The metric there is the fixed induced positive definite form. The map \(x\mapsto D^\top x\) is a surjective torus homomorphism. It sends Haar measure to Haar measure and the cutoff-weighted Haar measure to one with continuous density positive on a nonempty open set, by integrating over fibers. The induction hypothesis gives a common lower bound on each group's weighted mass in the form \(\int a|e^{ik_0x}w(D^\top x)|^2\ge c\|w\|^2\). Summing and using the vanishing cross terms contradicts the assumed loss of observation. This proves the lemma.

### Applying the lemma to the tensor

Suppose (SO6) fails along unit eigenfunctions of energies \(\lambda_l\to\infty\). Choose a limiting direction \(\xi\) and use smooth Fourier cutoffs as in the proof of the observation lemma, now with \(y_l=0,\ R_l=\sqrt{\lambda_l}\). The normalized tensor energy tending to zero is preserved by any fixed cutoff retaining positive norm. To justify this, write the nonnegative matrix square root of \(N_*(x)\) as a continuous matrix function \(T(x)\). Its commutator with the cutoff has norm \(o(1)\) by uniform approximation by smooth matrices and the displayed commutator bound. Coordinate derivatives commute with the cutoff, and \(\|dv_l/R_l\|=1\) in the constant metric. Hence \(\|T d v_l/R_l\|\to0\) persists after cutoff and normalization. A diagonal selection gives unit eigenfunctions \(w_l\) all of whose directions converge uniformly to \(\xi\). By Parseval,
\[
                  \|d w_l/R_l-i\xi w_l\|\longrightarrow0 .
\]
It follows that \(\int N_*(\xi,\xi)|w_l|^2\to0\). The positive lower bound on \(U_\xi\) contradicts observation of the exact shells. This proves (SO6), and hence the theorem.

The same reasoning gives the general bound \(d(d+3)-2\) for distinguishing dimensions at least \(d+1\) from at most \(d\) in this infinite-band flat class for \(d\ge3\). The largest list from \(h_0,\ldots,h_d\) omitting an index at least two costs \((d+1)(d+2)/2-3\), and the two endpoints add two. One still needs the full infinite choice of gaps in general, by SO2.
