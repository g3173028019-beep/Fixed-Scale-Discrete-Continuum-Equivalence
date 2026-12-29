# Restrictions on smoothness, diffusion and finite lists of local parameters

27 December 2026. These results distinguish local uniform ellipticity from long-time displacement and from a finite list of transition and observation parameters. They complement [GU](growth_max_uniform.md). We use lattice units in the estimates; multiply distances by \(a\) and squared displacements by \(a^2\) for physical units.

## 1. A spectral cost of slowly varying masses

Let \(P\) be a reversible stationary probability chain on \(\mathbb Z^n\) with strictly positive masses \(w_j\), jumps bounded in Euclidean length by \(R\), and spectral gap
\[
              \gamma=\inf_{f\perp1,\ f\ne0}
                       \frac{\langle f,(I-P)f\rangle_w}{\|f\|_w^2}>0 .
\]
The condition on the gap holds for any complete finite positive heat cutoff with simple constant and no spectral values at the cutoff on its orthogonal complement, whenever the complement is bounded away from 1. In particular for the complete first phases of a torus at fixed positive time, the gap is \(1-e^{-\tau\lambda_1}\). This does not follow from just matching an invariant subspace if higher hidden spectrum is allowed.

**Theorem GU1.** If
\[
            |\log w_{j+e}-\log w_j|\le\sigma
                                      \qquad(|e|_1=1),
\]
then \(\sigma>0\) and, for a stationary pair \(X_0,X_1\),
\[
    R^2\ \ge\ \mathbb E|X_1-X_0|^2
          \ \ge\ \frac{n\gamma}{\sinh^2(\sigma/2)} .                \tag{57}
\]
In particular \(R\ge\sqrt{n\gamma}/\sinh(\sigma/2)\). With a holding floor \(h\) one can replace the left side by \((1-h)R^2\). A nearest-neighbor floor \(\epsilon_0\) alone gives \(\sigma\le\log(1/\epsilon_0)\) as a valid choice, by detailed balance. The gradient and jump constants cannot all be tuned independently at a fixed nonzero gap.

**Proof.** A constant positive mass on the full lattice cannot be normalized. Write \(b=e^{-\sigma}\in(0,1)\). The coordinate marginals satisfy \(b p_j\le p_{j+1}\le b^{-1}p_j\). Each such probability on \(\mathbb Z\) has
\[
                    \operatorname{Var}p\ \ge\ \frac{2b}{(1-b)^2}.   \tag{58}
\]
Here the variance can be infinite. To verify this, choose any center \(t\) and shift to its nearest integer, so \(|t|\le1/2\). On the positive ray write \(p_j=b^j p_0+\sum_{i=1}^j b^{j-i}(p_i-bp_{i-1})\), and do the same on the negative ray. All differences are nonnegative. This decomposes the probability as a convex mixture of the normalized two-sided geometric law at zero and one-sided geometric laws starting at integers \(i\ge1\) or \(-i\) and extending outward. The first law has mean squared distance \(t^2+2b/(1-b)^2\) from \(t\). The positive one-sided law of least such distance starts at 1, and its excess over the first value is exactly \((1-2t)/(1-b)\). The negative side gives \((1+2t)/(1-b)\). This proves (58) by minimizing over the center. The marginal estimate is attained by the two-sided geometric law.

For each coordinate, clip its value to \([-A,A]\) before the gap inequality. Clipping is 1-Lipschitz, so the sum of the \(n\) Dirichlet forms is at most \(\mathbb E|X_1-X_0|^2/2\). The coordinate variances converge to the full variances by the independent-copy formula and monotone convergence of squared clipped differences. Thus the full second moments are finite, and (58) gives
\[
        \tfrac12\mathbb E|X_1-X_0|^2
                   \ge\gamma\sum_i\operatorname{Var} X_{0,i}
                   \ge n\gamma\,2b/(1-b)^2 .
\]
This is (57). \(\square\)

## 2. Long-time diffusion vanishes even without a gap

**Theorem GU2.** Let \(P\) be any reversible chain on a countable subset of Euclidean space with a stationary probability positive at every site. If \(\mathbb E_w |X_1-X_0|^2<\infty\), then
\[
             \lim_{k\to\infty}\frac1k\,\mathbb E|X_k-X_0|^2=0       \tag{59}
\]
both in stationarity and from every specified initial site. In the presence of a gap \(\gamma>0\) and bounded jumps \(R\), the second moments of \(w\) are finite and the stationary mean squared displacement is at most \(2R^2/\gamma\) for every \(k\). For positive semidefinite \(P\) this improves to \(R^2/\gamma\). A fixed starting site also has bounded displacement second moment uniformly in time in this case, with a constant depending on the site.

**Proof.** For real bounded \(f\), the spectral theorem on \([-1,1]\) and \(1-u^k\le k(1-u)\) give
\[
 \mathbb E_w |f(X_k)-f(X_0)|^2
                  \le k\,\mathbb E_w |f(X_1)-f(X_0)|^2 .          \tag{60}
\]
The same inequality holds for an unbounded finite-valued function with finite one-step squared energy by clipping and Fatou's lemma. Use it on the difference between a coordinate and that coordinate clipped at \(A\). The one-step energy of this tail tends to zero by dominated convergence, because the residual of clipping is 1-Lipschitz. The clipped coordinate itself has \(k\)-step squared displacement at most \(4A^2\). The triangle inequality in \(L^2\), division by \(\sqrt k\), then \(k\to\infty\) and \(A\to\infty\), prove (59) in stationarity. Each nonnegative conditional expectation from \(x\) is bounded by the stationary one divided by \(w_x>0\).

With a gap, the clipping argument of GU1 gives \(\sum_i\operatorname{Var}X_{0,i}\le R^2/(2\gamma)\), without any neighboring ratio hypothesis. The stationary squared displacement equals twice this variance sum minus twice the sum of lag-\(k\) centered covariances. Bound the absolute covariances by the variances, or use nonnegativity of all covariances of a function with itself under positive semidefinite \(P^k\). Conditional bounds follow as before. \(\square\)

Thus no strictly positive stationary law in this reversible class with bounded jumps can have positive long-time Euclidean diffusivity. Positive one-step covariance and uniformly positive bonds, as in GU, are fully compatible with (59). Long time in (59) is an obstruction on a fixed chain; it does not define the observational equivalence by a limit.

## 3. Nonzero drift far from the center when there is a gap

**Theorem GU3.** Under the hypotheses of GU1, suppose in addition \(\rho=\|P|_{1^\perp}\|<1\). This holds for a positive semidefinite gapped chain. Write \(m(j)=\sum_z z P(j,j+z)\). Then
\[
          \limsup_{|j|_1\to\infty}|m(j)|_1
                       \ \ge\ \frac{2\log(1/\rho)}{\sigma}.        \tag{61}
\]
If only the one-sided spectral gap is known, apply this result to \((I+P)/2\) to get the lower bound \(4\log(1/(1-\gamma/2))/\sigma\) for the original drift. In particular convergence to a centered law uniformly outside large balls is impossible under these conditions.

**Proof.** On this infinite lattice \(\rho>0\) since projection onto constants has unbounded jump range. Reversibility and the contraction bound on the orthogonal complement imply
\[
           P^k(x,y)\le w_y+\rho^k\sqrt{w_y/w_x}
\]
by testing against the normalized coordinate vectors. Let \(0<v<2\log(1/\rho)/\sigma\). The chance from \(x\) of displacement of one-norm at most \(vk\) is at most
\[
         w\big(\{|y|_1\ge |x|_1-vk\}\big)
                       +(2vk+1)^n(\rho e^{\sigma v/2})^k .
\]
It tends to zero for \(k\to\infty\) with \(|x|_1-vk\to\infty\). If the limsup of drift were below \(v\), select \(u<v\) bounding the drift one-norm outside some fixed ball. For starts \(|x|_1\ge k^2\), bounded jumps keep the whole \(k\)-step path outside that ball for large \(k\). The sum of the conditional mean increments has one-norm at most \(uk\), while the martingale difference sum has expected squared Euclidean norm at most \(kR^2\) by orthogonal increments. Thus the chance of displacement greater than \(vk\) tends to zero by Cauchy–Schwarz and Markov's inequality, a contradiction. The lazy modification halves the drift and has norm at most \(1-\gamma/2\) on the mean-zero subspace. \(\square\)

## 4. A finite list of local parameters cannot suffice

Lower bounds on all positive rates do **not** imply that the rates assume finitely many values. The following obstruction does not require a spatial dimension, a lower probability bound, algebraicity of any rate, or a complete low cutoff.

**Theorem GU4.** Suppose the positive-gap protocol includes both real and imaginary parts of a torus character \(\chi\) with heat action \(K\chi^j=\eta^{j^2}\chi^j\), \(0<\eta<1\), on all integral powers. In any countably atomic reversible realization with uniformly bounded row support, it is impossible for the set of all transition entries and the set of values of both real probes to be simultaneously finite. Equivalently, there cannot be finitely many local rows decorated by the observed tuple, even up to relabeling the destinations. If the observed tuple has finite image as in GU, the transition entries themselves must assume infinitely many distinct values.

**Proof.** Let \(g\) denote the complex transported probe. The propagated-word isometry on the reached space, or a Gram comparison with the constant alone, gives the pointwise identity
\[
            (P M_{\bar g})^k(P M_g)^k1
                     = \eta^{(2k^3+k)/3}1 .                        \tag{62}
\]
Indeed on the continuum the frequencies visit \(1,2,\ldots,k,k-1,\ldots,0\), and the sum of their squared values is the indicated exponent. On the discrete side the squared norm of the difference from that constant is fixed by joining the two propagated words and by their means. Every wait in this Gram identity is strictly positive. Positive masses therefore give the identity at every site.

Assume both lists of parameters finite, and let \(\mathcal S\) be their union, including the conjugated values. At any one fixed starting site the left side of (62) is a sum of at most \(D^{2k}\) products of \(4k\) entries of \(\mathcal S\), with row support at most \(D\). We prove that such exact identities cannot yield the stated powers of a number strictly between zero and one.

Let \(F=\mathbb Q(\eta,\mathcal S)\). Choose a finite transcendence basis \(\mathbf t\) over \(\mathbb Q(\eta)\) so \(F\) is a finite extension of \(\mathbb Q(\eta)(\mathbf t)\). Represent multiplication by each listed scalar as a square matrix over this base field using one fixed vector-space basis of \(F\). The right side of (62) now acts as the scalar matrix \(\eta^{(2k^3+k)/3}I\). The entries of the finitely many generating matrices have only finitely many denominators to avoid. If \(\eta\) is algebraic, specialize \(\mathbf t\) at a rational tuple avoiding their zeros, leaving all generating matrices over \(\mathbb Q(\eta)\). If \(\eta\) is transcendental, regard it as one more indeterminate, and specialize it too to a rational number in \((0,1)\) avoiding these same denominators jointly with a rational tuple for \(\mathbf t\). Such a choice is possible since a nonzero rational polynomial cannot vanish on every rational point of an open box. The same specialization preserves **every** identity: each uses only sums and products of the fixed matrices. Denote the resulting real algebraic number by \(\eta'\in(0,1)\).

After specialization, multiply each generating matrix by one common positive integer \(M\) to make every entry an algebraic integer. This is possible for a finite algebraic list by clearing the leading coefficients of integer minimal polynomials. Each diagonal entry on the right is now
\[
                           M^{4k}(\eta')^{(2k^3+k)/3}.
\]
By the left side it is a nonzero algebraic integer in one fixed number field. Under every embedding into \(\mathbb C\) it has modulus at most \(C^k\) for a finite constant \(C\), by the finite list of matrix sizes, norms and number of products. Its field norm is a nonzero integer, so at the chosen real embedding its modulus is at least \(C^{-k([E:\mathbb Q]-1)}\) for that field \(E\). This contradicts the cubic negative exponent of \(\eta'\). \(\square\)

Uniformly bounded support can be dropped from the finite-list assertion if the entries of the stochastic matrix already range in a single finite set: its least positive value bounds the row cardinality. The same argument applies when the entries and probe values have expressions from a fixed finite generating list by sums of exponentially many linearly long products, as long as the resulting expression for the whole word still has subcubic length and logarithmic term count. A quantitative version follows below.

## 5. A sharp local denominator exponent

Use support balls in steps. For a fixed site \(x\), consider the finite list of entries on transitions with both ends in \(B_R(x)\), and of observed values \(g,\bar g\) there. One measure of expression size relative to a fixed finite generating list of complex scalars is the least \(h\ge1\) such that every value in this ball can be written as a sum of at most \(e^h\) products, each of at most \(h\) generators (include \(0,1,-1\)). If some entry has no expression, set \(h=+\infty\). Then \(h\ge cR^2\) uniformly over centers for large \(R\) in the setting of GU4. Indeed the word (62) at \(k=\lfloor R/2\rfloor\) now expands to at most \(D^{2k}e^{4kh}\) products of length at most \(4kh\). Pad by identities and apply the same matrix specialization once for the fixed generating list, including \(\eta\) in its field. The resulting lower bound at the chosen embedding is \(\exp(-Ckh)\), which forces the claim.

There is a particularly sharp version involving common denominators. Suppose \(\eta=1/2\). Let \(q_x(R)\) be the smallest positive integer such that multiplying every value on the list by \(q_x(R)\) gives an algebraic integer. Put \(q_x(R)=+\infty\) when no such integer exists.

**Theorem GU5.** In every realization satisfying (62) and bounded row support, at every site and \(k\ge1\),
\[
             v_2(q_x(2k))\ \ge\
                          \left\lceil\frac{2k^2+1}{12}\right\rceil   \tag{63}
\]
whenever the denominator is finite. Here \(v_2\) is the exponent of 2 in the positive integer. Conversely on a square \(d\)-torus with \(b_v=2^{-|v|^2}\), each prescribed finite cutoff containing the first phases admits an exact model on every \(a\mathbb Z^n,\ n\ge d+1\), with all positive entries uniformly bounded below, all nearest-neighbor edges present, and
\[
                    \log q_o(R)=O((1+R)^2)                        \tag{64}
\]
at a fixed origin \(o\). All entries and the finite list of observed values belong to one number field. The same order holds at each fixed center, with constants allowed to depend on it. Thus quadratic logarithmic denominator growth is attainable despite the fixed positive probability floor. This is an arithmetic assertion about exact local data, independent of the large cardinality constants of GU.

**Lower bound.** Multiply (62) by \(q_x(2k)^{4k}\). All products on the left are algebraic integers, so the rational number \(q_x(2k)^{4k}2^{-(2k^3+k)/3}\) is an integer. This gives (63). No common field or degree bound on the algebraic constants is needed for the lower bound.

**Upper bound, choosing the leaf weights.** We adapt the equal-slot proof of GU at the single indicated time. The issue with arbitrary geometric weights is that square roots of masses of merged intervals might create infinitely many algebraic extensions. Use a law whose square-root ratios on aligned dyadic intervals are rational.

For \(l\ge0\) put
\[
        t_l=2^{-2^l-1},\qquad
        A_l=\frac{1-t_l^2}{1+t_l^2},\qquad
        B_l=\frac{2t_l}{1+t_l^2},\qquad A_l^2+B_l^2=1 .
\]
On the line choose one of the two half-lines \(x\ge0,\ x<0\) equally. The corresponding magnitude index is \(j=x\) or \(j=-1-x\), respectively. Choose its binary digits independently, with probabilities \(A_l^2,B_l^2\) for 0 and 1 at position \(l\). The sum of nonzero-digit probabilities converges, so the law is concentrated on finite integers: the probability of any nonzero digit after position \(m\) is bounded by the tail of this sum. Every integer has positive mass. With \(C_*=\frac12\prod_l A_l^2>0\) the singleton probability is
\[
             \mu_1(x)=C_*\prod_{l:\ {\rm bit}_l(j)=1}
                                         (B_l/A_l)^2 .
\]
It is comparable uniformly to \(4^{-|x|}\): in fact \((B_l/A_l)^2=4^{-2^l}(1-t_l^2)^{-2}\) and the product of all the correction factors converges to a finite positive number. Take \(\mu=\mu_1^{\otimes n}\) in (40) of GU. In one coordinate use the reversible Metropolis step
\[
       D(x,x\pm1)=\tfrac14\min(1,\mu_1(x\pm1)/\mu_1(x))
\]
and hold otherwise. All nonzero entries have a uniform floor since adjacent mass ratios are bounded. This step is positive semidefinite by holding at least \(1/2\). Its gap is positive by comparison with the geometric law \(4^{-|x|}\) normalized to a probability: both the Dirichlet forms and variances are comparable since the edge weights are one quarter the minimum of adjacent masses, and variance is the infimum over constants of a squared norm. GU §3 gives the geometric gap, with its proof valid also at \(b=1/4\) by replacing the step floor by \(1/16\). Take a sufficiently large fixed tensor power as in (45). The local ratio bound in (44) and the positive floor in (46) still hold with finite constants. Therefore GU §§2–5 apply, with no need for the slow-variation choice in its §§6–7.

**Arithmetic of merged boxes.** A dyadically aligned interval of length \(2^k\) lies on a single half-line and corresponds to fixing all binary digits from \(k\) onward while leaving the lower ones free. The negative-side reversal \(j=-1-x\) preserves the aligned intervals. Its probability divided by \(C_*\) is the square of
\[
              \left(\prod_{l<k} A_l^{-1}\right)
                   \prod_{\substack{l\ge k\\ {\rm bit}_l(j)=1}}
                                         B_l/A_l .                \tag{65}
\]
For any cluster \((u,z)\) the preimage \(F_u^{-1}(z)\) under GM (2) is a box of aligned dyadic intervals, one in each coordinate. Indeed within each parent the two distinct displaced child centers either remain separate or coincide at the parent. They are strictly interior to its doubled coordinate interval. Thus each preimage is one child or one parent, with the fixed type shifts simply subtracted first. Extra coordinates give singletons. Intersections of such boxes are empty or again aligned boxes by nesting in each coordinate. Formula (65) controls \(\mu_u(z)\), joint masses of two coupled anchors and all singleton masses, with the same global factor \(C_*^n\). Consequently every square-root ratio in (41) of GU is rational up to \(\sqrt S\). Every conditional probability in \(R_u^*R_{u'}\) is a ratio of two such masses and is rational. The global factor, which need not be evaluated, cancels everywhere.

For the trivial torus group take \(\lambda(v)=\|v\|_\infty,\ \varphi_i(v)=|v_i|\) and integral interpolation widths. The profile angles in (42), (48) of GU use only finitely many cosines and sines of rational multiples of \(\pi\) or of \(\arccos(1/\sqrt S)\). Their complex exponentials are algebraic by taking integer roots. The nonzero tensor entries are drawn from a finite list because only residues modulo the fixed integer width occur. The overlap weights also have a finite algebraic list. Take \(\epsilon\) rational in the conditional perturbation. The cyclic phases, component codes, low amplitudes and all conditional covariance matrix entries belong to finite algebraic lists. In bounded matrix size there are only finitely many such matrices, and the positive square roots have algebraic entries by spectral interpolation on their distinct real eigenvalues. Thus all the conditional labels, including the high ones, take values in one finite algebraic list. This argument applies to the finite phase scheme in GM §10 and GU §4. All the remaining prefactors apart from \(2^{-|v|^2}\) are products or sums of numbers from that finite list and the rational ratios just described. This proves the number-field assertion for the transitions and the probes.

**Common denominators on a ball.** At a cluster in a cell of norm \(O(1+R)\), its raw anchor has norm \(O(1+R)\). During each stage of (2) in GM one of the first two coordinates is a nonzero odd multiple of \(s\) or \(2s\), so \(s=O(1+R)\), and hence \(|u|_1<4s=O(1+R)\). Every leaf in the relevant preimages has norm \(O(1+R)\) by GM (3). Every active tensor frequency has \(|v_i|\le J+T(u_i+1)\) with the fixed widths of (10) in GM. The initial frequency interval is bounded independently of \(R\). Therefore every active \(|v|^2\) is \(O((1+R)^2)\). All cells in a support ball about the origin meet these spatial bounds since one step moves a uniformly bounded cell distance.

For all boxes, intersections and singleton ratios involved in a ball, only digits \(l\le\lceil\log_2(C(1+R))\rceil\) in (65) are needed. The numerators and denominators of \(A_l,B_l\) have logarithms \(O(2^l)\). A product of **both** their numerators and denominators up to this last digit, each raised to a common fixed power, has logarithm \(O(1+R)\). This single integer clears all rational factors from (65), including ratios and their square roots in the previous paragraph. The power needed is bounded because \(n,N\) are fixed and every term in one transition involves only a fixed number of these factors, including the paths in the \(N\)-th matrix power of the mean motion. Holding terms are sums of the same ratios and constants. A sum of terms with a common denominator needs no further denominator. The finitely many algebraic constants from the profile and label choices require one additional fixed clearing integer. Finally one power of 2 with exponent \(O((1+R)^2)\) clears every heat multiplier. This proves (64). \(\square\)

The quantitative conclusion distinguishes the rarity of an entry's exact arithmetic representation from smallness of the entry itself. All positive entries in this example remain uniformly away from zero.
