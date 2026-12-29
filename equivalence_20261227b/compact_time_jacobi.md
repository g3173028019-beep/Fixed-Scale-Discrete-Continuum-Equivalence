# Quadratic exponential filters for interval and curved shell records

27 December 2026. This is a second proof of the one-step result [CTS](compact_time_shells.md), extending it to products with Jacobi coordinates. The new filter produces quadratic-range exponential tests on a single shell by two nested excursions. It uses only the positive transition coefficients between adjacent shells, the quadratic heat eigenvalues and the observed product rule. In particular diagonal entries of a Jacobi recurrence need not vanish.

## 1. Statement

Allow all products of [CTS](compact_time_shells.md), now also with any finite number of the interval factors of [Theorem J](../dimensions_20261227/intrinsic_jacobi.md). For the interval factors take nonatomic coordinate laws, in particular all the beta intervals in that application. Let \(d\) count the real dimensions of the spherical, projective and torus factors, plus **one** per interval factor. For an interval this is the dimension of its observed coordinate, which can be smaller than its least possible smooth realization dimension. Retain each of these coordinates among the probes. For a sphere or projective space the whole coordinate or projector list of CS remains required. Let \(S_x\) denote the occupied joint labels of the reached row at \(x\), including the polynomial degree on every interval.

**Theorem CTJ.** At one fixed positive step,
\[
     \sup_x |S_x|=\infty
         \quad\Longrightarrow\quad
                  \sup_x|B_k(x)|\ge c k^{d+2}
              \quad\text{for all sufficiently large integers }k.
 \tag{CTJ1}
\]
This gives the uniform energy-row bound at the first admissible dimension for products of the beta intervals. In particular it applies to the single Jacobi record with smooth minimum four and Euclidean minimum two. It also applies in all the cases of CTS. For them the present proof replaces the analytic cell and differential transcendence argument by the exponential-equation theorem used in [KP](../dimensions_20261227/kernel_planes.md). For a single interval, sphere or projective factor neither external ingredient is necessary.

The comparison is through all lengths at positive integer gaps with the stated bounded probes and one reversible step. More generally we need only bounded-degree propagation of the row operations \(M_fK\), including \(K\), into the span of neighboring rows. As in CTS, infinite uniform ball suprema are trivial. We work on the reached product space itself in the stated coordinates.

## 2. Words detecting the sign of a shell change

For one selected nontorus factor write its level as \(m\in\mathbb N_0\), with energy already incorporating the time,
\[
       Q(m)=A m^2+B m,\quad A>0,\quad A+B>0,\qquad
       s_m=2Am+B,\qquad z_m=e^{s_m},\quad Z_m=z_m+z_m^{-1}.
\]
Use \(U\) for the multiplier on a full joint level, including all other factors. In the curved case the degree normalization is that of CS, so \(B=Ac\) there. In the interval case the multiplier coordinate has a three-term symmetric Jacobi matrix with strictly positive off-diagonal entries.

Consider a list of \(l\) marked positions \(0\le t_1<\cdots<t_l<N\) in a length-\(N\) word, counted from the left. Unmarked letters are \(K\). At a marked position use an observed multiplication followed by \(K\). In application order from right to left, write the shell increments as \(\sigma_l,\ldots,\sigma_1\in\{-1,0,1\}\). Put \(d_i=\sum_{j>i}\sigma_j\). The part depending on the schedule for such a path is
\[
           U^N \exp\left(-\sum_i t_i E_i\right),
      \qquad E_i=Q(m+d_i+\sigma_i)-Q(m+d_i).
 \tag{CTJ2}
\]
This is the telescoping expression of Q3. For the interval use the Jacobi coefficients along the path. In the curved case use the following prescribed finite linear combination of words for each excursion of \(2k\) marked slots.

Use the decomposition \(t(x,y)=\sum_a d_a f_a(x) f_a(y)\) of the zonal variable of [CS Section 3](../dimensions_20261227/curvature_shells.md). Pair the two outermost slots of the excursion, then the next two outermost slots, continuing inward. Each pair independently sums over the same \(a\) at its two ends with coefficient \(d_a\). The resulting operator of the excursion is diagonal in the curved degrees. Its shell expansion is given by (CTJ2) on the paths whose two halves are reverse traversals of each other, with each pair weighted once by the outgoing transition coefficient \(u_m,l_m\) or \(w_m\) of the zonal recurrence at the corresponding shell. To verify this, if the inside has a kernel scalar \(c_j\) at each degree \(j\), surrounding it by a summed pair multiplies that kernel by \(t(x,y)\). By CS Section 3 its multiplier at \(m\) becomes
\[
           l_m c_{m-1}+w_m c_m+u_m c_{m+1},
\]
with no lower term at zero. Intervening powers of heat only multiply the current degree by their own heat values. Starting from the innermost heat power and expanding gives exactly the stated paths and weights. In particular a path having only permitted nonzero increments has positive weight. This calculation applies to a product of two such excursions independently, since each returns to the initial degree. On the remaining factors only heat acts.

Write \(\mathcal T_i\) for increasing \(t_i\) by one on scheduled expressions, so on a fixed path its scalar is \(e^{-E_i}\). Fix a template of signs \(\xi_i\in\{-1,1\}\). Apply the product of the following commuting schedule polynomials, interpreting \(\mathcal T_i^{-1}\) as decreasing a scheduled time by one:

* At each position use \((\mathcal T_i-1)^2\).
* For \(\xi_i=\xi_{i+1}\) use \((\mathcal T_i\mathcal T_{i+1}-1)^2\).
* For \(\xi_i=-\xi_{i+1}\) use \((\mathcal T_i\mathcal T_{i+1}^{-1}-e^{-2A})^2\).

Each index occurs in at most three factors, with absolute total shift at most six. Start and end slack of at least six and successive spacings at least thirteen suffice. All actual words still have strictly positive waits between insertions and a final positive wait. No negative heat power is applied.

The first factors kill all stationary increments. When two successive nonzero increments are opposite, \(E_i+E_{i+1}=0\). When they are equal, \(E_i-E_{i+1}=2A\). Hence any surviving path agrees with the entire template or its negative. The first two families of factors are nonzero on every legal intended path by strict increase of \(Q\) on nonnegative integers. At an intended turn from \(m'\) with first step \(\sigma\), the difference is \(-2A-2\sigma s_{m'}\), so the third factor can vanish only at \(\sigma s_{m'}=-2A\). It never vanishes at an up-then-down turn, since \(s_{m'}\ge B>-A\). At the other turn it is nonzero for all sufficiently high initial degrees. The squared comparison factors are nonnegative and independent of the starting schedule.

## 3. The quadratic range

Take \(4k\) positions in four consecutive groups of \(k\) each. The template in **written order** is
\[
                        (+)^k\,(-)^k\,(-)^k\,(+)^k .
\]
For a curved factor use two separately nested excursions on the two halves, not one nesting of all \(4k\) positions. The comparison across the middle enforces the common template sign. Both signs of the nominal path return to their initial degree. All intermediate degrees exceed one if \(m\) is sufficiently large compared with \(k\), for example \(m\ge k+3\) under the assumptions on \(A,B\). There both orientations have strictly positive weight.

Since \(E_i=\sigma_i s_m+A(2d_i\sigma_i+1)\) on a moving step, the time-schedule term contributed by the second summand is the same for the two orientations. Divide by this nonzero numerical factor. Denote the weights including all the comparison factors by \(H_+(m),H_-(m)\), assigning zero to illegal paths. The resulting diagonal word combinations have values
\[
                U^N\big(H_+(m)z_m^{-w}+H_-(m)z_m^{w}\big),
                    \qquad w=\sum_i t_i\xi_i .
 \tag{CTJ3}
\]
Take baseline times \(6+13(i-1)+Jk\lfloor(i-1)/k\rfloor\) with a fixed positive integer \(J\). These times plus their reflected partners have constant sum, so the balanced palindromic signs give \(w=0\) at baseline. Within each group add nondecreasing shifts between zero and \(Jk\). The sum of these shifts fills every integer in \([0,Jk^2]\), by taking two consecutive integer values in suitable multiplicities. The baseline reserves ensure the required spacing. We may take \(N=O_J(k)\) common to all choices. This gives both signs of every integer \(w\) with \(|w|\le 2Jk^2\).

Adding (CTJ3) at \(w\) and \(-w\) thus realizes all
\[
             U^N H_k(m) P(Z_m),\qquad
              H_k=H_++H_-,\qquad \deg P\le 2Jk^2
 \tag{CTJ4}
\]
by the two-term recursion for the symmetric Laurent powers. The common factor \(H_k\) is nonnegative and nonzero for \(m\ge k+3\). This already supplies the high-degree tests required below.

For a factor which must instead be isolated at **any** degree, including small ones, take two slots with opposite template signs. In the curved case use one nested pair. The same comparison rules retain the up-then-down path at every \(m\) with positive weight by Section 2. After the common schedule scalar is removed, take the three successive legal time differences \(a=13,14,15\) and a single common \(N\). Call the corresponding scalar parts \(F_a(m)=H_+(m)z_m^a+H_-(m)z_m^{-a}\), with signs interchanged if necessary. These weights refer only to the two-slot template. We have \(F_{14}>0\) and \(F_{13}+F_{15}=Z_m F_{14}\). Products and linear combinations therefore realize all polynomials of degree at most \(Ck\) in \(Z_m\), times a common everywhere positive factor including the heat power, with length \(O(k)\). The values \(Z_m\) are distinct on \(m\ge0\), since \(|2A(m+1)+B|>|2Am+B|\). Thus every single shell can be isolated from its width-\(2k\) neighborhood at linear word cost.

## 4. Diagonal rank on an arbitrary minimal slice

Use the inclusion-minimal coordinate set \(I\) of [CTS Section 4](compact_time_shells.md) with unbounded slice cardinalities over the rows. Again each degree is one coordinate and the entire torus is another. Fixing even one more active coordinate leaves at most a common finite \(C_0\) occupied labels. Assume some degree coordinate is active. At fixed \(k\), discard every tuple whose degree in any active factor is less than \(k+3\). This costs at most \(|I|C_0(k+3)\) tuples. Thus arbitrarily large finite sets of remaining tuples are available. The common factors of (CTJ4) are positive on these tuples.

Write \(x_i=2A_i m_i+B_i\) for the active degree variables. If the torus is active include its \(p\) real coordinates \(x'_j=2D(q,e_j)\). Let \(x\) denote the combined real vector, with \(E=-\log U\). After subtracting or adding constants contributed by fixed coordinates, \(E\) is a strictly positive definite quadratic form in \(x\) plus a constant. In particular the graph of \(E\) has at most two intersections with any affine line. Use the positive exponential variables
\[
        Z_i=e^{x_i}+e^{-x_i},\qquad X'_j=e^{x'_j},\qquad U=e^{-E}.
\]
The diagonal tests include products of powers through \(k^2\) in each \(Z_i,X'_j\), and powers through \(k\) in \(U\), up to a common nonzero factor on the retained tuples. Use (CTJ4) separately on each active factor, the torus zero-displacement test of CTS Section 2, and at most \(k\) additional idle letters.

On any sufficiently large finite set of the retained tuples these tests have rank at least \((k+1)(k^2+1)\). Otherwise **every pair** of distinct variables from the preceding list satisfies a nonzero bivariate polynomial relation, of degrees bounded by \(k^2\) in the first variables and by \(k\) for \(U\). Indeed the monomial rectangle for every pair has at least the indicated size. After substituting \(Z_i=z_i+z_i^{-1}\) these are nonzero Laurent polynomials in the associated basic exponential variables \(z_i=e^{x_i},X'_j,U\). Nonzeroness follows by the highest powers of the substituted variables.

Here is the uniform consequence of these relations. The evaluations of all the basic exponential variables lie in a fixed finite-rank multiplicative group. For the degrees its generators come from the finitely many \(A_i,B_i\), and for the torus from the entries of the fixed form. The total energy uses only integer combinations of these same real coefficients. Fixed complementary labels could alternatively be absorbed into the coefficients of the Laurent polynomials. For one pair expand its polynomial and choose a minimal vanishing subsum at each zero. Dividing by one of the summands gives a nondegenerate equation in the tuple of ratios of the monomials. This tuple lies in a finite-rank multiplicative group, with rank bounded independently of the coefficients. The uniform bound of [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) bounds the number of possible tuples in terms of the finite exponent box and the group rank. For any such tuple, taking the logarithm of one nontrivial monomial ratio gives a nonzero real affine linear equation on the corresponding two coordinates of \((x,E)\). The union over subsums is still uniformly finite.

Choose one resulting equation for each pair. Their simultaneous affine solution set has dimension at most one. Otherwise two coordinate projections on its direction space could be chosen linearly independent, in conflict with the equation for precisely that pair. Taking the union gives a uniformly bounded number of affine lines and points at fixed \(k\). Each meets the graph of the strictly convex quadratic in at most two points. Since \(x\) determines the active labels, the size of the retained test set was bounded. This proves the claimed rank.

For one varying degree and fixed complementary coordinates a direct argument replaces the preceding arithmetic input. The monomials \(U^j Z^a\) with \(j\le k,a\le k^2\) expand into exponentials with distinct quadratic and linear rates after collecting common terms. Their independence as functions follows successively from the quadratic coefficient indexed by \(j\) and the highest linear rate indexed by \(a\). The repeated Rolle argument of CTS Section 3 bounds the number of real zeros of any nonzero combination at fixed \(k\), proving full rank on sufficiently large distinct degree sets.

## 5. From diagonal rank to spatial growth

Use the triangular procedure of CTS Section 4 on a slice where the rank just proved is attained. Each radius-\(2k\) neighborhood in that slice has at most \(C_0(4k+1)\) occupied tuples, by the chosen active degree coordinate. This includes any discarded low degrees. At each selection include **all** the evaluation vectors from the earlier occupied neighborhoods in the span to be avoided. The polynomials themselves are defined there even when a common factor vanishes. After \(c k^2\) selections there is still enough rank for the triangular argument, decreasing \(c>0\) if necessary. Use the two-slot factors of Section 3 and the torus interpolation of CTS to isolate one coordinate from each bounded window. This kills every outside-slice tuple in the earlier and current testing windows, and leaves a single nonzero input in the current one. The total word cost remains \(O(k)\).

The rank from that one input under \(k\) subsequent letters is at least \(\binom{k+d}{d}\), also with the interval factors. Indeed the [CG polynomial-shadow argument](../dimensions_20261227/curvature_growth.md) needs \(d\) algebraically independent multipliers and no annihilation of a nonzero heat image by a nonzero polynomial in them. Choose the ordinary spherical, projector and torus coordinates giving full local rank, and all the interval coordinates. Each interval law is nonatomic, so its one-variable polynomial zero sets are null, and the corresponding multivariable assertion follows by induction and Fubini. On the other factors a nonzero polynomial in coordinates of full local rank is a nonzero real analytic function on a connected analytic manifold and has a null zero set. This follows locally by Taylor expansion in one variable and induction on the dimension, then a countable chart cover. The combined tuple therefore satisfies the required polynomial condition. All the observed multiplications move their chosen joint index by at most one, so the earlier output tests vanish and the present one retains this rank. As in CTS the total rank is at least \(c k^2\binom{k+d}{d}\).

If \(I\) consists only of the torus, apply CTS Section 5 with the fixed interval indices included in the slice. In the coefficient field encode each interval factor by one independent polynomial variable, with the degree-\(m\) orthonormal polynomial represented by its nonzero leading coefficient times the monomial of degree \(m\). The positive Jacobi off-diagonal coefficients ensure all these leading coefficients are nonzero. Taking the highest-degree component of a product is multiplication of these classes. Adjoining the new variables preserves the integral domain in that proof. The same \(k^{p+2}\) independent torus columns over the fraction field and \(k^{d-p}\) highest-degree outputs therefore give the claim. Without a torus this case is absent.

All the independence tests take place in the span of rows over a ball of radius \(O(k)\) from the chosen site. Since \(k\) was arbitrary and all word-length constants are fixed, monotonicity gives (CTJ1). \(\square\)

For a complete smooth cutoff whose reached record is the stated product, the joint label bound implies a uniform bound on the number of distinct reached energies at every row, irrespective of degeneracies. At \(n=d+1\) and with a holding floor the interval conclusion of [DI](degree_times_interval.md) follows. If more observations are added, the same conclusion for the entire reached space requires that these coordinates already reach that space, as they do for the product model itself.
**Finite checks.** [The sign-filter diagnostics](compact_time_checks.py) enumerate 19,926 paths for \(k=1,2\) and three linear coefficients in the energy. Exactly twelve pass, the two common signs in each of the six cases. The test also verifies the mirrored halves, equal schedule-independent energy terms and zero baseline exponent. The proof covers arbitrary \(k\).
