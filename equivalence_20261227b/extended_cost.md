# Two independent logarithmic scales cannot support the critical comparison

The absolute-continuity bound [ED](extended_dispersion.md) rules out a class of moving probability alphabets with two genuinely independent real parameters. The key step is a singularity theorem for the limiting logarithms of finite symmetric matrices. It uses rational grids of slopes and a one-sided derivative of a concave function. The number of grid intervals can tend to infinity **after** taking the limiting function, so there is no competition between that number and the size of the pieces used in the graph decomposition.

## 1. Result and scope

Use the critical balls \(S_R\) in (ED11), with \(N_R=|S_R|\asymp R^m\), reached rank \(D_R\ge c R^m\), and inner boundary size \(e_R=O(R^{m-1})\). The entries below are transition probabilities alone. No phase information is included in their parametrization.

**Theorem EC2.** Suppose along a subsequence \(R\to\infty\) there are positive parameters \(x_R,y_R\) with
\[
       \frac{-\log x_R}{R^2}\longrightarrow\alpha>0,\qquad
       \frac{-\log y_R}{R^2}\longrightarrow\beta>0,\qquad
                             \alpha/\beta\notin\mathbb Q .
                                                               \tag{1}
\]
Fix a finite list of nonzero polynomials \(G_i(X,Y,Z)\) with real coefficients and positive degree in \(Z\). Call a row good if every nonzero entry \(p\) of the row of \(P_{S_R S_R}\) satisfies \(G_i(x_R,y_R,p)=0\) for at least one \(i\). Then the fraction of rows failing this test has strictly positive lower limit. The same statement holds directly for entries in symmetric counting coordinates.

This allows rational functions of the two parameters, varying choices among different roots at different edges, and identically constant entries. For example a proposed three-value alphabet \(\{a_R,b_R,1-a_R-b_R\}\) is excluded if the two small probabilities have positive finite orders on the quadratic scale with irrational ratio. The conclusion also applies if two such parameters can be obtained by a fixed rational change of the proposed alphabet and the original entries are algebraic over them by fixed relations. The conditions need only hold on the subsequence being tested.

The single-parameter root-separation argument of [MAW](end_review_windows.md) has no common discrete step directly available for (1). Conversely (1) does not include arbitrary pairs of moving numbers. The argument below does not exclude all finite moving alphabets. The example [XV](extended_values.md) shows why an unconditional singularity assertion about the spectra of all finite-alphabet graph sequences would be too strong.

## 2. A grid lemma for concave spectral functions

Let \(J\) be an open interval containing an irrational \(\theta_0\). Let \(F(s,\theta)\) be locally Lipschitz and concave in the two variables on \((0,\infty)\times J\). Suppose for every rational \(p/q\in J\), \(q\ge1\), the function \(F(s,p/q)\) is affine on each open interval \((j/q,(j+1)/q)\) in \(s>0\). Then
\[
         -\partial_s^2 F(\,\cdot\,,\theta_0)
                          \quad\text{is singular to Lebesgue measure}.  \tag{2}
\]
Here the second derivative is distributional and its negative is a locally finite positive measure by concavity.

**Proof.** Choose rationals \(p_i/q_i\to\theta_0\) on one side, with \(q_i\to\infty\) and \(0<|\delta_i|=|p_i/q_i-\theta_0|\le q_i^{-2}\). For existence, pigeonhole the first \(n+1\) fractional parts of multiples of \(\theta_0\) into \(n\) equal intervals. This gives \(1\le q\le n\) with \(|q\theta_0-p|\le1/n\). The denominators cannot stay bounded, and one side occurs infinitely often.

Fix any compact interval \(I\subset(0,\infty)\) with nonempty interior. By concavity in \(\theta\) the difference quotients at \(\theta_0\) from this side converge pointwise to a bounded measurable function \(G(s)\) on \(I\). Local Lipschitz control on a rectangle gives convergence in \(L^1(I)\). Let \(\bar G_i\) be the cell averages of \(G\) on the \(q_i\)-grid in \(I\). These converge to \(G\) in \(L^1\), by approximating \(G\) by continuous functions. Consequently
\[
  \big\|F(\cdot,\theta_0)-F(\cdot,p_i/q_i)+\delta_i\bar G_i
                                      \big\|_{L^1(I)}=o(q_i^{-2}). \tag{3}
\]
This one-sided linear correction is necessary. A Lipschitz estimate by itself would only give \(O(q_i^{-2})\).

Take a nonnegative smooth bump \(\psi\) supported strictly inside \((0,1)\) with positive integral. On each whole grid cell inside \(I\) use the bump \(\psi(q_i s-j)\), and put zero elsewhere. The resulting smooth test \(\psi_i\) has second derivative bounded by \(C q_i^2\). Its second derivative integrates to zero against every function affine separately on those cells, with no matching of endpoint values needed. By (3),
\[
     \int\psi_i\,d(-\partial_s^2 F(\cdot,\theta_0))\longrightarrow0 .
\]
For any \(L^1(I)\) density \(g\), the integral \(\int_I\psi_i g\) tends to \((\int_0^1\psi)(\int_I g)\), first for continuous functions by cell summation and then by approximation. The measure is positive. Its absolutely continuous part must therefore vanish on \(I\). Exhausting \((0,\infty)\) proves (2). \(\square\)

## 3. Fixed algebraic entries in a monomial chart

We give the reduction to real Laurent series explicitly. Work on a subsequence as in (1), and suppose the asserted fraction of exceptional rows tends to zero. Delete those rows and the corresponding columns. Passing from the probabilities to counting coordinates, every remaining nonzero entry is
\(\sqrt{P_{ij}P_{ji}}\) by detailed balance, including the diagonal. The nonzero entries are therefore among the values of a fixed finite family of algebraic functions of \(x_R,y_R\). Indeed take roots in a splitting field of the finitely many polynomials over \(\mathbb R(X,Y)\), and adjoin the square roots of all pairwise products. These are finitely many algebraic elements. Equivalently use the polynomials obtained by multiplying \(Z^2-a b\) over the lists of conjugate roots \(a,b\), which have rational-function coefficients by symmetry. Clear the denominators. A finite number of exceptional polynomial loci from clearing, leading coefficients or taking squarefree parts can be excluded. Every fixed nonzero polynomial in \(X,Y\) is nonzero at \((x_R,y_R)\) eventually, since its nonzero monomials have distinct exponential orders by (1).

There are new positive parameters \(u_R,v_R\) and a finite list of real, convergent Laurent series \(f_h(u,v)\), bounded below in both exponents, with the following properties along the sequence.

1. The possible remaining entries belong to the list evaluated at \((u_R,v_R)\).
2. The limits \(-R^{-2}\log u_R\to a>0,\ -R^{-2}\log v_R\to b>0\) exist with \(\theta_0=a/b\) irrational.
3. Each series is algebraic over \(\mathbb C(u,v)\).

To prove this, include the nonzero leading coefficients and discriminants of the squarefree polynomials in the finite list of factors to avoid. In each factor the unique least-weight monomial for the weight vector \((\alpha,\beta)\) remains the unique least one in a common open cone. Choose positive integral vectors \((a_1,a_2),(b_1,b_2)\) in this cone on opposite sides of \((\alpha,\beta)\), so their positive span contains that vector in its interior. Under
\[
                     X=U^{a_1}V^{b_1},\qquad Y=U^{a_2}V^{b_2}
\]
each factor is a monomial times a polynomial nonzero at the origin. Indeed all other exponents increase in both coordinates. Thus on a sufficiently small product of two punctured complex disks each leading coefficient and discriminant is nonzero. The distinct roots form local holomorphic graphs there. They continue along every path by these graphs and the polynomial root bound on compact subpaths. Continuation permutes a finite set. The product of the punctured disks retracts onto a two-torus, whose two circular generators suffice for all the permutations. Substitute \(U=u^N,\ V=v^N\) for a common multiple of the orders of the two permutations on every list. The roots are now single-valued holomorphic functions on the smaller punctured product.

The polynomial root bound, obtained by comparison of the leading term with the remaining terms, bounds every root there by \(C|u|^{-A}|v|^{-B}\) with fixed nonnegative integers \(A,B\). Multiplying by \(u^A v^B\) gives a bounded holomorphic function extending to the full bidisk, for instance by the two circle Cauchy integrals. This proves the required convergent Laurent expansions. The positive real inverses of the two monomial substitutions give \(u_R,v_R\). Their limiting weights are obtained by an invertible rational matrix, so both are positive and their ratio is irrational.

In such a Laurent series a nonzero coefficient of smallest \(\theta_0 i+j\) in the exponent pair \((i,j)\) is unique. It dominates along the sequence. To justify the infinite tail, multiply by a fixed monomial to make both exponents nonnegative. The Taylor coefficients are bounded by \(C_0 C_1^{i+j}\) by convergence on a smaller bidisk. The terms with \(i+j\) above a fixed sufficiently large bound are exponentially smaller than the leading monomial by the positive lower bound on both weights. The remaining list is finite and its gap is strict. Hence the imaginary part of a branch on positive real arguments either vanishes identically or is nonzero eventually on the sequence. Discard branches never used after some index. The others have real coefficients. Likewise each retained nonzero series has nonnegative leading order there by boundedness of the measured entries. This order stays nonnegative on a common open interval of ratios about \(\theta_0\), since zero order at this irrational ratio requires the exponent pair \((0,0)\). Shrink to a bounded interval \(J\) with closure in \((0,\infty)\). The finitely many retained functions have nonnegative order throughout \(J\).

## 4. A uniform degree bound for the logarithmic pencil

For a nonzero Laurent series \(f\) define
\[
          v_\theta(f)=\min\{\theta i+j:[u^i v^j]f\ne0\}
                          \qquad (\theta\in J).
\]
The minimum exists by the lower exponent bounds and positivity of the weights. It is additive under multiplication. The product of the two finite initial Laurent polynomials is nonzero, even at a rational ratio with ties. Consequently the rule extends to the fraction field by subtraction. For a polynomial in the fixed list of series of total degree at most \(n\ge1\), having nonzero value \(f\) as a series, we claim
\[
     0\le v_\theta(f)\le C n,\qquad
     |v_\theta(f)-v_{\theta'}(f)|\le C n|\theta-\theta'|.        \tag{4}
\]
The constants are independent of the number and sizes of the scalar coefficients and of the chosen polynomial.

The lower bound follows from the list's nonnegative orders. For the upper bound take the finite extension of \(\mathbb C(u,v)\) generated by the fixed list and use the matrices of multiplication in a fixed basis. These matrices have a common polynomial denominator and bounded-degree numerators. The matrix for \(f\) therefore has a common denominator of degree \(O(n)\) and numerators of degree \(O(n)\). Its characteristic polynomial has nonzero constant term by invertibility of multiplication by \(f\). Clearing denominators gives an equation
\[
                     \sum_{h=0}^{d_0} c_h(u,v) f^h=0,\qquad
               c_0\ne0,\qquad \deg c_h\le C' n .
\]
Here \(d_0\) is the fixed field degree and \(c_h\) are polynomials. Every nonzero coefficient has order between zero and \(C''n\). If \(v_\theta(f)>C''n\), the constant term alone has smallest order, impossible. This proves the upper bound even for cancellations producing unusually late first terms. Each exponent of the series \(f\) is bounded below by \(-C_2 n\) in both coordinates by the input list. Thus every minimizing pair in \(J\) lies in \([-C_3 n,C_3 n]^2\) by the upper bound and the compact range of positive weights. The minimum is one of finitely many affine functions with these integer coefficients. This proves the Lipschitz bound and concavity in \(\theta\).

Consider a finite real symmetric matrix \(A(u,v)\) of size \(n\) made of the list entries and zeros, with the same entry on both sides of each edge. Set
\[
      \det(I+z A(u,v)^2)=\sum_{j=0}^n c_j(u,v)z^j .
\]
The nonzero coefficients form the consecutive list \(0\le j\le r\) with \(c_0=1\). Indeed the coefficients are sums of squared minors of order \(j\) of \(A\), and the real series give no cancellation of the leading squared terms. Equivalently evaluate along any irrational positive ratio in \(J\), where every nonzero coefficient and minor has its predicted order and the evaluated matrix is symmetric. Its rank eventually equals the largest nonvanishing minor size. Write \(L_j(\theta)=v_\theta(c_j)\). These functions are concave, have size and Lipschitz constant at most \(C n\) by (4), and \(L_0=0\).

For an irrational \(\theta\in J\) evaluate at \((u,v)=(t^\theta,t)\) as \(t\downarrow0\). This is only an evaluation of the auxiliary Laurent functions. The \(r\) nonzero absolute eigenvalues \(\sigma_i\) in descending order give
\[
             \prod_{i=1}^j \sigma_i^2\le c_j
                        \le 2^n\prod_{i=1}^j\sigma_i^2 .
\]
Thus \(L_j(\theta)-L_{j-1}(\theta)\) are the limiting orders of the squared eigenvalues. They are nonnegative because the entries remain bounded at this fixed \(n\), and they are nondecreasing in \(j\). By continuity these properties hold at every \(\theta\in J\). Write the increments as \(w_j(\theta)\). At the actual parameters \((u_R,v_R)\), the same computation at fixed matrix size gives
\[
                \frac{-2\log\sigma_j}{b R^2}
                               \longrightarrow w_j(\theta_0)
                                    \quad(1\le j\le r),          \tag{5}
\]
where \(b=\lim -R^{-2}\log v_R>0\). The rank eventually equals \(r\).

The normalized function
\[
 \begin{split}
  F_A(s,\theta)
    &=\frac1n\sum_{j=1}^r\min(w_j(\theta),s)\\
    &=\frac1n\min_{0\le j\le r}
                        \{L_j(\theta)+(r-j)s\}
                           \qquad(s>0)
 \end{split}                                                    \tag{6}
\]
is jointly concave as the minimum of concave functions. Its Lipschitz constants in both variables are bounded independently of \(n\), as is the first moment \(n^{-1}L_r(\theta)\). At a rational ratio \(p/q\) every \(L_j(p/q)\) is in \(q^{-1}\mathbb Z\) by its monomial formula, hence so is every increment. Thus \(F_A(s,p/q)\) is affine within each grid cell of Section 2. It is important to use the individual increments of the ordered squared eigenvalues here. Arbitrary intersections of affine functions in the second line of (6) alone would allow larger denominators.

## 5. Passage to the dispersed spectrum

After removing the \(o(N_R)\) exceptional rows and columns, apply the greedy partition of [SCL](focus_review_collapse.md) with any fixed \(\epsilon>0\), discarding at most another \(\epsilon N_R\) sites. The retained principal matrix is a direct sum of pieces of size at most \(M_\epsilon\), independently of \(R\). Indeed in any remaining induced graph a ball of bounded radius has next sphere of size at most \(\epsilon\) times its size, since repeated failure would give exponential growth past the uniform polynomial bound. Retain that ball and remove its next sphere before continuing. No edge joins two retained pieces. Work in symmetric counting coordinates and pad the direct sum by zeros on deleted sites.

For fixed \(\epsilon\) there are only finitely many matrices of the type in Section 4 and size at most \(M_\epsilon\). For each edge use the same series branch for its two equal entries. Along a further subsequence the fractions of the original \(N_R\) sites belonging to each piece type converge to numbers \(\alpha_A\) with \(\sum_A\alpha_A\le1\). Define
\[
  \nu_\epsilon=\sum_A\frac{\alpha_A}{n_A}
                  \sum_{j=1}^{r_A}\delta_{w_{A,j}(\theta_0)},\qquad
  F_\epsilon=\sum_A\alpha_A F_A .
\]
Formula (5) gives convergence to \(\nu_\epsilon\) of the empirical measures of the nonzero eigenvalue logs of the retained matrices, scaled as in (5) and divided by \(N_R\). The measures have mass at most one and first moment at most \(C\) by (4), uniformly in \(\epsilon\). In particular they are tight. The functions \(F_\epsilon\) are uniformly bounded and uniformly Lipschitz on the relevant rectangles.

Take \(\epsilon\downarrow0\) along a subsequence with \(\nu_\epsilon\) converging weakly to \(\nu\) on \([0,\infty)\) and \(F_\epsilon\) converging locally uniformly to \(F\). The latter is jointly concave and retains all the rational-grid identities. At \(\theta_0\) it equals \(\int\min(s,w)\,d\nu(w)\), by bounded continuous testing. The negative second derivative in \(s>0\) equals \(\nu|_{(0,\infty)}\). The grid lemma implies that \(\nu\) is singular, allowing also a possible atom at zero.

On the other hand (ED11), used with a fixed small loss in reached rank, gives at least
\[
               N_R\left(c-C\sqrt{|I|}-C(1+L)/R\right)
\]
nonzero absolute eigenvalues outside any fixed union \(I\) of \(L\) bounded open intervals in the rescaled logarithmic coordinate of (5). Here \(|I|\) is its total length. Indeed the unscaled length is \(bR^2 |I|/2\) and \(e_R/N_R=O(1/R)\). We may drop the additional small-eigenvalue threshold in that lower count. The padded direct sum differs from the full compression by rank at most \(2(\epsilon+o(1))N_R\) since only the deleted rows and columns were changed. On nonzero eigenvalues in the complement the count discrepancy is at most \(C(1+L)(\epsilon+o(1))N_R\) by the signed interval rank bound of [EWA](end_windows.md). The complement is closed in the rescaled coordinate, so passage first to the fixed-piece limit and then to the weak limit gives
\[
                           \nu(I^c)\ge c-C\sqrt{|I|}.           \tag{7}
\]
The constants are independent of \(I\) and of the partition. No absolute continuity for the hidden summand of the full compression is assumed.

A finite singular measure has a compact null set carrying all but \(c/4\) of its mass. Cover that compact set by finitely many bounded open intervals with total length small enough that the right side of (7) exceeds \(c/2\). This contradiction proves Theorem EC2. The proof takes the deletion fraction to zero for each fixed union of intervals. The later grid argument takes place on the limiting function, so the number of grid cells never multiplies a fixed positive deletion error. \(\square\)

## 6. More parameters and the cost of exceptional directions

Two consequences distinguish the obstruction from an assertion that all limiting spectral laws of moving alphabets are singular.

**Simultaneous approximation.** Theorem EC2 also holds for \(p+1\) parameters with finite positive, rationally independent limiting weights \(\lambda_1,\ldots,\lambda_{p+1}\), provided
\[
             \liminf_{q\to\infty} q\,
          \operatorname{dist}(q\theta_0,\mathbb Z^p)<\infty,\qquad
          \theta_0=(\lambda_1,\ldots,\lambda_p)/\lambda_{p+1}.
                                                                \tag{8}
\]
The assertion for \(p=1\) needs no extra assumption. To check the generalization, choose \(p+1\) independent positive integral rays in the common cone of strict leading exponents containing the weight vector in the interior of their positive span. One may first take a small real simplex about the normalized direction in an affine section and then approximate its vertices by rational directions. The punctured product now has \(p+1\) circular generators, and a common power gives single-valued Laurent branches as before. All degree bounds in Section 4 use the fixed number of variables and the positive lower and upper bounds on their normalized weights. The new ratio vector still satisfies (8). Indeed multiplying the vector \((a,q)\) of a simultaneous approximation by a fixed rational matrix and clearing its fixed denominators gives integer approximations with new last coordinate comparable to \(q\), since the limiting last coordinate is positive. The error before normalization stays \(O(1/q)\).

For the grid argument take rationals \(a_i/q_i\) from (8). After a subsequence the unit directions of \(a_i/q_i-\theta_0\) converge. Concavity gives the one-sided directional derivative in that limiting direction, and Lipschitz continuity bounds the error in replacing the varying unit direction by its limit. Dominated convergence now gives (3) with \(\delta_i=\|a_i/q_i-\theta_0\|\) and that directional derivative for \(G\). The rest of the proof is unchanged.

**A necessary curvature condition without (8).** In the monomial chart of Section 3 with \(p\) ratio variables, let \(F(s,\theta)\) be any of the limiting functions of Section 5. If \(-\partial_s^2 F(\cdot,\theta_0)\) has a nonzero absolutely continuous part, there is a compact interval \(I\subset(0,\infty)\) on which the concave function
\[
                       J(\theta)=\int_I F(s,\theta)\,ds
\]
has a large departure from linearity at \(\theta_0\). Specifically, for every sufficiently large \(q\) and any supporting slope \(b_0\) of \(J\) from above at \(\theta_0\),
\[
 \sup_{\|h\|_\infty\le1/q}
        \big(J(\theta_0)+b_0\cdot h-J(\theta_0+h)\big)
          \ \ge\ \frac{c_I}{q^2\operatorname{dist}_\infty(q\theta_0,\mathbb Z^p)} .
                                                               \tag{9}
\]
Here the parameter is interior and irrational. The constant may depend on the limiting law and the number of variables.

To prove (9), choose \(I\) with positive mass of the absolutely continuous part. Interpolate \(F(s,\cdot)\) from the vertices of the grid cube of mesh \(1/q\) containing \(\theta_0\), using the product of the linear interpolation weights in each coordinate. The value \(G_q(s)\) at \(\theta_0\) is at most \(F(s,\theta_0)\) by concavity. It is affine in each \(s\)-grid cell of mesh \(1/q\). Testing their difference against the second derivatives of the tiled bumps of Section 2 gives
\[
              \int_I (F(s,\theta_0)-G_q(s))\,ds\ge c_I'/q^2
\]
for all sufficiently large \(q\). Put \(r=\operatorname{dist}_\infty(q\theta_0,\mathbb Z^p)\). The nearest vertex has interpolation weight at least \(1-pr\) and displacement at most \(r/q\). The departure from the supporting affine function is nonnegative, convex and zero at the origin of displacement. Thus at this nearest vertex it is at most \(r\) times the supremum in (9). The other vertices together have weight at most \(pr\). The interpolated affine function gives exactly its value at the center of evaluation. Combining the bounds proves (9).

For every fixed limiting function \(F\), the ratio vectors giving such an absolutely continuous part in fact have Hausdorff dimension at most \(p-1/p\). Use only intervals \(I\) with rational endpoints, a countable choice, and work on compact boxes in the parameter domain with a fixed positive margin. By pigeonholing \(n^p+1\) simultaneous fractional parts in \(n^p\) boxes there are arbitrarily large \(q\) with \(r\le q^{-1/p}\). Thus for infinitely many dyadic \(t\downarrow0\) the supremum on the left of (9), with radius \(t\) in place of \(1/q\), is at least \(c\,t^{2-1/p}\). Here use \(1/q\le t<2/q\) and restrict to a countable list of positive lower bounds \(c\).

For \(y\) in the enlarged parameter box put
\[
    E_t(y)=\sum_{i=1}^p\big(2J(y)-J(y+3pt e_i)-J(y-3pt e_i)\big).
\]
This is nonnegative. Relative to any supporting affine function at \(y\), the departure on the whole cube of radius \(3t\) about \(y\) is bounded above by \(E_t(y)\). Indeed every point in the cube is an average of the \(p\) axial points with displacements \(p h_i e_i\), and each axial departure is bounded by the corresponding pair of endpoint departures by convexity. If \(\|y-\theta_0\|_\infty\le t\), the same affine function therefore approximates \(J\) within \(E_t(y)\) on the cube of radius \(2t\) about \(\theta_0\). The slope of any supporting affine function at \(\theta_0\) differs in each coordinate from the first slope by at most \(E_t(y)/t\), by testing at \(\theta_0\pm t e_i\). Hence the departure at \(\theta_0\) on its cube of radius \(t\) is at most \((p+1)E_t(y)\).

By integration along coordinate lines, \(\int E_t(y)\,dy=O(t^2)\) over the enlarged box. In each centered difference the interior terms cancel after translation, and the two remaining boundary strips of length \(3pt\) integrate differences of size \(O(t)\) by Lipschitz continuity. Every disjoint radius-\(t\) cube centered at a point with the indicated large departure therefore contributes at least \(c' t^{p+2-1/p}\) to the integral. A maximal disjoint family has cardinality at most \(C t^{-p+1/p}\), and its doubled cubes cover all such points. Summing the Hausdorff costs over the dyadic scales proves the dimension bound for the limsup set. This statement is for a fixed limiting family of labeled piece statistics. It cannot be applied uniformly to an uncountable collection of changing graph families.

Thus in addition to failing (8), a surviving full-rank quadratic-scale description must occur at exceptional directions of its own limiting concave functions. No obstruction is concluded here for all such directions, for arbitrarily large logarithmic scales with escape of mass, or for singular parameter regimes lacking the independent monomial orders of the chart.
