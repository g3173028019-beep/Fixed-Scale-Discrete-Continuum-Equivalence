# Surface rigidity from transverse variation

This continues [OA](orbits.md) and [HY](hyperbolic.md). Let \(T=A\) be a hyperbolic integral automorphism of \(\mathbb T^2\), let \(H\) be a continuous self-map sending each periodic orbit into itself, and use a flat metric with the stable and unstable lines as orthogonal axes. Write \(\Lambda>1\) for the expanding modulus. The two eigenvalues have absolute values \(\Lambda,\Lambda^{-1}\), with signs unrestricted. In particular the inverse has the same expansion rate.

**Theorem SF.** If \(H\) is Hölder of exponent \(\alpha>1/3\), then \(H=A^k\) for some integer \(k\). The conclusion also holds for modulus \(O(t^{1/3}(\log(1/t))^{-p})\) with \(p>1\). Thus the single-state functional determines a hyperbolic surface automorphism up to reversal against any such competitor, with no nonsingularity assumption. All statements apply after a topological identification in whose coordinates the transported competitor has this regularity.

The idea is to look for variation of one **transverse coordinate** along a leaf. The points already known to follow exact iterates can contribute only countably many transverse values. The exceptional points need only have a null set of transverse values, a weaker requirement than missing the whole leaf.

## 1. The exceptional set

By (HY1) we have, for a constant \(C\) independent of \(N,x\),
\[
  \min_{|i|\le N}d(Hx,A^ix)\le r_N,
        \qquad r_N=C\Lambda^{-\beta N},\quad
                         \beta=\alpha/(1-\alpha).
\]
Here we may assume \(\alpha<1\) by weakening a Lipschitz bound. For the stated logarithmic modulus, use instead \(r_N=C\Lambda^{-N/2}N^{-3p/2}\) for large \(N\), by substitution in (HY1) and \(\log(1/(C'\Lambda^{-N}\delta_N))\gtrsim N\).

Write \(E=\bigcup_{i\in\mathbb Z}\{x:Hx=A^ix\}\) and define
\[
             B_{N,i,j}=\{x:d(A^ix,A^jx)\le 2r_N\},
               \qquad |i|,|j|\le N+1,\ i<j .
\]
Then \(X\setminus E\) is contained in the limsup of their unions. Indeed if no overlaps occur beyond a finite stage, the indices supplying the approximations at adjacent stages agree. The limit is an actual iterate. By the Haar endomorphism calculation in HY3 each \(B_{N,i,j}\) has area \(O(r_N^2)\), so \(E\) has full Haar measure.

## 2. Directional sections

Work on a small coordinate rectangle, writing \((u,s)\) for unstable and stable coordinates and \(H_s\) for the stable component of a local lift of \(H\). Fix \(s\). On the unstable segment with that parameter, each finite iterate takes stable coordinate equal to its stable multiplier times \(s\) up to a projected lattice vector. The set of \(H_s\)-values supplied by \(E\) on this segment is therefore countable.

For \(i<j\) at stage \(N\), take
\[
                 a_{N,j}=r_N\Lambda^{-\max(0,j)} .
\]
Partition each unstable segment into intervals with lengths between \(a_{N,j}/2\) and \(a_{N,j}\), keeping those meeting \(B_{N,i,j}\). Their union, over all \(s\), has area \(O(r_N^2)\), since varying the unstable coordinate by \(a_{N,j}\) changes both iterates by at most \(r_N\). Thus the integral over \(s\) of the number kept is \(O(r_N^2/a_{N,j})\). Closed cells and compact intersection projections ensure measurability. On a kept interval the length of the \(H_s\)-image is at most \(C a_{N,j}^\alpha\). Consequently the integral of the sum of the covered output lengths over pairs at stage \(N\) is bounded by
\[
 C r_N^{1+\alpha}\sum_{i<j}\Lambda^{(1-\alpha)\max(0,j)}
        \ \le\ C' N r_N^{1+\alpha}\Lambda^{(1-\alpha)N}.
\]
In the logarithmic case use \(\alpha=1/3\) and the extra factor \(O(N^{-p})\), since every interval has exponentially small length. The series over \(N\) converges for \(\beta(1+\alpha)>1-\alpha\), equivalent to \(\alpha>1/3\), or in the logarithmic case by \(\sum_N O(N^{1-3p})<\infty\).

For almost every segment, the transverse values from the limsup set therefore have Lebesgue measure zero, by summing the tail of the covers. Together with the countable values from \(E\), the whole continuous image has measure zero. Connectedness makes it a singleton. Continuity extends this to every segment. Applying the argument in the other direction, with \(A^{-1}\), gives the corresponding assertion on stable segments.

## 3. Exact rigidity

On the rectangle the lift now has independent coordinates \((U(u),V(s))\). For almost every \((u,s)\) some exponent \(k\) works. For almost every \(u\), the equation
\[
                  U(u)=\lambda_u^k u+c_u
\]
determines at most one integer \(k\) and one projected lattice value \(c_u\), since \(|\lambda_u|=\Lambda\), and different affine lines meet at most once. Here \(c_u\) ranges over the projection of the lattice, a countable set. Similarly for the stable equation. These two almost-everywhere defined exponents on independent coordinates agree almost everywhere on the rectangle. Fubini makes both constant almost everywhere. Thus one iterate equals \(H\) throughout the rectangle by continuity. Overlapping rectangles contain nonperiodic points, so the index is global. The scalar implication follows from the periodic containment argument in OA and equality at the constant test.

## 4. First crossings and a stronger threshold

A first-passage argument improves the preceding variation estimate. Set
\[
     b_0=\frac{\sqrt{17}-3}{4},\qquad
     \alpha_0=\frac{b_0}{1+b_0}
               =\frac{\sqrt{17}-3}{\sqrt{17}+1}\simeq0.2192 .
\]

**Theorem SC.** On the two-torus the conclusions of SF hold whenever \(\alpha>\alpha_0\). In particular one quarter suffices. The proof uses only periodic containment, so singular competitors are permitted.

We may assume \(0<\alpha<1\) and use \(\beta=\alpha/(1-\alpha)>b_0\). Write \(\lambda_u,\lambda_s\) for the signed expanding and contracting eigenvalues. In these coordinates the torus is the quotient by a lattice \(\mathcal L\) with the separation property
\[
      |m_u m_s|\ge c>0\qquad (0\ne m\in\mathcal L).                 \tag{SC1}
\]
Neither projection vanishes by contraction in one time direction and discreteness. Apply an integer power of \(A\) making the two absolute coordinates comparable up to a factor \(\Lambda^2\). Their product is unchanged, and the resulting nonzero lattice vector has length bounded below. This proves (SC1).

Suppose \(H_s\) varies on a small horizontal segment of fixed stable coordinate \(s\). Inside its interval of values choose a short nonempty open interval \(I\). Taking first passages from one endpoint, shortening the segment if necessary, gives a monotone choice \(U(w)\) with
\[
     x(w)=(U(w),s),\qquad y(w)=H(x(w))=(V(w),w),\qquad w\in I
\]
in the fixed lifts. Either monotonicity direction suffices. The functions are measurable, \(U,V\) are bounded, and no regularity of \(V\) is assumed.

**Two estimates for typical transverse values.** Uniformly for positive integers \(n\) and small \(r\), the Lebesgue measure of the set of values \(w\) for which \(d(A^n x(w),y(w))\le r\) is at most
\[
                              C r\Lambda^{n/2}.                 \tag{SC2}
\]
Indeed each such value supplies a lattice vector \(m\) with
\[
     |\lambda_u^n U(w)-V(w)-m_u|\le r,\qquad
     |\lambda_s^n s-w-m_s|\le r .
\]
For two values separated by \(\Delta w\ge4r\), the lattice difference is nonzero and its stable coordinate has absolute value at most \(2\Delta w\). By (SC1), its unstable coordinate has absolute value at least \(c/(2\Delta w)\). Choosing the original interval sufficiently short to absorb \(2\sup|V|+2r\) gives
\[
               |U(w)-U(w')|\,|w-w'|\ge c'\Lambda^{-n}.
\]
In an ordered \(4r\)-separated list of successful values, sum the square roots of these inequalities over successive pairs. The total is bounded by Cauchy–Schwarz using the length of \(I\) and the variation of the monotone \(U\). Thus a maximal list has size \(O(\Lambda^{n/2})\), proving (SC2). For nonpositive \(n\) the bound is \(Cr\): \(m_u\) stays bounded and \(m_s\) lies in a translate of a fixed bounded interval, leaving only boundedly many lattice points.

A second fact about almost every \(w\) is that no two different sufficiently remote negative times of \(y(w)\), both of size comparable with \(N\), can approach one another exponentially in \(N\). Precisely, for fixed \(0<c_1<C_1\), \(\eta>0\), almost surely for all large integers \(N\) and distinct \(a,b\in[c_1N,C_1N]\),
\[
                  d(A^{-a}y(w),A^{-b}y(w))>\Lambda^{-\eta N}.   \tag{SC3}
\]
The unstable coordinate difference in the lift is bounded and the stable one is \((\lambda_s^{-a}-\lambda_s^{-b})w\). The latter coefficient has absolute value \(D\gtrsim\Lambda^{\max(a,b)}\). The number of lattice points in the relevant bounded-width strip of length \(O(D)\) is \(O(D)\). Each yields an interval of length \(O(\Lambda^{-\eta N}/D)\). Summability over \(O(N^2)\) pairs proves (SC3). Strict rational choices of constants make the assertion simultaneous as needed.

**Records.** Choose constants
\[
                b_0<b<b'<\min(\beta,1/3).
\]
For almost every \(w\), by (SC2) and summability, at every sufficiently large horizon \(N\) any successful index in \([-N,N]\) at tolerance \(C\Lambda^{-\beta N}\) must be positive and at least \(2b'N\). The bound for the discarded choices is \(O(N\Lambda^{-(\beta-b')N})\). In particular no exact finite iterate works. There are infinitely many positive strict record indices
\[
 n_1<n_2<\cdots
\]
at which the distance to \(y=y(w)\) is smaller than at every earlier positive time. Apply (HY1) at horizon \(n_{i+1}-1\) to obtain, for all large \(i\),
\[
  d(A^{n_i}x,y)\le C'\Lambda^{-\beta n_{i+1}},\qquad
                   n_i\ge 2b n_{i+1}.                            \tag{SC4}
\]
The next index is at least as accurate. Put \(l_i=n_{i+1}-n_i\), \(R_i=\lfloor b n_{i+1}\rfloor\). The difference of the two lattice equations at these indices, translating the earlier equation by \(A^{l_i}\), gives
\[
       |(\lambda_s^{l_i}-1)w-m_s|\le C''\Lambda^{-\beta n_{i+1}},
                       \qquad |m_u|\le C''\Lambda^{l_i}
\]
for a lattice point \(m\). For fixed \(l\) there are \(O(\Lambda^l)\) relevant points since \(m_s\) is bounded, and \(|1-\lambda_s^l|\) is bounded below for \(l\ge1\). Summing over \(l<b n_{i+1}\) and all possible \(n_{i+1}\) shows again by summability that almost surely eventually
\[
                           R_i\le l_i\le (1-2b)n_{i+1}.         \tag{SC5}
\]

**Consecutive overlaps.** Both records in (SC4) track the same \(y\) for times \(|j|\le R_i\), with error at most \(C'\Lambda^{-(\beta-b)n_{i+1}}\). Comparing their overlapping portions yields
\[
   d(A^t y,A^{t-l_i} y)\le 2C'\Lambda^{-(\beta-b)n_{i+1}}
         \qquad(l_i-R_i\le t\le R_i).                            \tag{SC6}
\]
The interval \(J_i=[l_i-R_i,R_i]\) has length at least \((4b-1)n_{i+1}-2\). Since \(R_{i+1}\ge R_i\), the intersection \(J_i\cap J_{i+1}\) has length bounded below by a positive constant times \(n_{i+1}\) for all large \(i\). Indeed the additional lower-end constraint leaves at least
\[
     R_i-(l_{i+1}-R_{i+1})
      \ge (1+b)n_{i+1}-(1-b)n_{i+2}-2
      \ge \left(1+b-\frac{1-b}{2b}\right)n_{i+1}-2 ,
\]
positive to first order because \(2b^2+3b-1>0\).

Take an integer \(t\) near the middle of the intersection. Both \(l_i-t\) and \(l_{i+1}-t\) are bounded below by a positive constant times \(n_{i+1}\), since \(l_i,l_{i+1}\ge R_i\) and \(t\) is far below \(R_i\). Both are bounded above by a fixed multiple of \(n_{i+1}\) by (SC4). Infinitely often the two lags differ because \(l_i\to\infty\). But applying (SC6) twice makes these two distinct negative iterates exponentially close, contradicting (SC3).

A nonempty interval of transverse values is impossible. Thus every unstable segment maps into one unstable leaf locally. Reverse time for the stable segments and conclude by Section 3. This proves SC.

## 5. Logarithmic continuity and the measurable inverse

There is a separate recovery statement far below any positive Hölder exponent. Use normalized Haar probability \(m\) and assume
\[
                 \omega_H(t)=O((\log(1/t))^{-p})\quad(t\downarrow0).
\]

**Theorem SM.** For \(p>1\), periodic containment already gives
\[
         Hx=A^{k(x)}x\quad\text{for }m\text{-almost every }x,
          \qquad m\{|k|>N\}=O(N^{2-2p}).                          \tag{SM1}
\]
For \(p>3/2\), suppose in addition that \(H\) is an expansive homeomorphism with shadowing, transitive, and that its single-state data agree with those of \(A\). Then there is a measurable, Haar-preserving conjugacy of \(H\) to \(A\) or \(A^{-1}\) which moves each point **along its own** \(A\)-orbit almost everywhere. This last assertion also holds whenever \(H\) is a Haar-preserving ergodic homeomorphism with periodic containment and the same positive Haar entropy as \(A\).

**Proof of (SM1).** The bound (HY1) gives \(r_N=C N^{-p}\) in place of the exponential approximation radius. Use only the dyadic horizons \(N=2^j\). If consecutive indices differ, two distinct iterates with absolute exponents at most \(2N\) come within \(2r_N\) of one another. The total Haar measure of this event is at most \(C'N^2r_N^2\) by the same difference-endomorphism estimate as before. The geometric tail from the chosen dyadic scale is \(O(N^{2-2p})\). Off that tail the minimizing index stays fixed and its error tends to zero. The exponent is measurable and unique off the countable periodic set. Interpolating between dyadic scales proves (SM1). In particular \(k\) is integrable when \(p>3/2\).

**Haar entropy in the stated application.** By [OR](orbits.md), in the expansive shadowing case the two maps have the same pressure on all continuous potentials. Their invariant probabilities and measure entropy functions thus agree. To recall why this holds, on an expansive system any partition of diameter strictly below the expansivity constant is generating in both time directions by compactness. For a given probability choose such a finite partition with null boundaries. Entropy is upper semicontinuous at that probability by taking the infimum of normalized finite join entropies. The closed convex hypograph of the affine entropy function on invariant probabilities is determined by the pressure support values. Indeed a strict separating functional above the hypograph at an invariant measure must have positive vertical coefficient and can be normalized to one. The invariant simplex itself follows by scaling the horizontal potentials to infinity, since entropy is bounded. This proves the assertion by the variational principle. Haar is ergodic for \(A\) by the Fourier argument in HY3, hence also ergodic for \(H\) by equality of the invariant simplexes. Its entropy for \(A\) is positive, for instance by the exponentially small area of sufficiently small length-\(n\) Bowen balls, bounded by \(C\Lambda^{-n}\) by lifting the successive differences below the lattice separation threshold. The joins of a sufficiently fine finite partition inherit this mass bound.

**Orbit index and entropy.** Here are details of the measured time change to clarify that orbit equality is a conclusion. Suppose \(H\) is Haar-preserving ergodic with integrable displacement and equal positive Haar entropy. Work on an invariant conull set, intersecting all integer translates of the full-measure conditions under both maps. Since \(H\) is invertible and sends almost every point into its \(A\)-orbit, it permutes that orbit on this set. Put
\[
        c_n(x)=\sum_{j=0}^{n-1}k(H^j x),\qquad
                       v=\int k\,dm .
\]
Then \(H^n x=A^{c_n(x)}x\), and \(c_n/n\to v\) almost everywhere, also in backward time using the signed sums. In fact
\[
                         h_m(H)=|v| h_m(A).                       \tag{SM2}
\]
We include the entropy argument. The partition by \(k\) has finite Shannon entropy by comparison with a probability proportional to \(e^{-|j|}\) on the integers. For a finite partition \(\mathcal P\), the \(H\)-name of length \(n\) is determined on a set of probability tending to one by the \(A\)-name of the join of \(\mathcal P\) with the displacement partition on the integer interval
\[
      [n\min(v,0)-\epsilon n,\ n\max(v,0)+\epsilon n]
\]
with endpoints rounded outwards. The partial sums stay there by the ergodic theorem, and the displacement symbols tell how to follow them. The error in entropy divided by \(n\) tends to zero: charge one bit for failure and the full finite-alphabet name on failure. Taking rates and then \(\epsilon\downarrow0\) gives the upper bound in (SM2).

For the lower bound read at each \(H\)-step the displacement and the \(\mathcal P\)-symbols of the entire \(A\)-segment joining the current index to the next, including endpoints. This partition has finite entropy bounded by that of the displacement plus \((1+\int |k|\,dm)\log|\mathcal P|\). Its length-\(n\) name supplies every symbol between index zero and \(c_n\), even across reversals. When \(|v|>0\) this includes a fixed oriented interval of length \(\lfloor n(|v|-\epsilon)\rfloor\) with probability tending to one. The same failure bound gives the opposite inequality by taking rates and the supremum over finite partitions. For \(v=0\) the upper bound alone suffices.

Thus \(|v|=1\), and we can replace \(A\) by its inverse to have \(v=1\). In the integer indexing of an \(A\)-orbit the permutation is \(j\mapsto j+k(A^j x)\). The expected total number of arrows crossing the cut from negative to nonnegative integers in either direction is \(\int |k|\,dm\), by summation and invariance. The expected signed count is \(v=1\). Every \(H\)-orbit runs from minus infinity to plus infinity by the ergodic theorem at each point in our conull set. It therefore contributes exactly one to the signed count. Almost surely there is just **one** such orbit.

For completeness, the final conjugacy is the integrable orbit-equivalence mechanism of [Belinskaya's theorem](https://arxiv.org/abs/2201.06662). At \(x\), write \(F_H(x)\) and \(F_A(x)\) for the two nonnegative halves of the common orbit, including the present point. Their symmetric difference is finite by the drift and the single-orbit conclusion. Set
\[
          b(x)=|F_H(x)\setminus F_A(x)|-|F_A(x)\setminus F_H(x)|.
\]
Then \(b(Hx)=b(x)+k(x)-1\), by deleting the present point from the first half and moving the second cut by \(k(x)\). Hence \(x\mapsto A^{-b(x)}x\) intertwines \(H\) and \(A\), bijectively on each common orbit. It is measurable and preserves Haar by partition into its integer shifts. This proves SM.

The estimates above do not prove topological rigidity without a modulus on the surface. The first-passage argument needs sufficiently long overlapping windows of accuracy, and (SM1) estimates only almost-everywhere displacement.
