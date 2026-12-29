# Sharp finite-length obstructions with one factor per instant

27 December 2026. Fix a positive heat step on a flat \(d\)-torus. The finite band contains \(1\) and both real parts and imaginary parts of a lattice basis of characters. In this basis let \(\chi_p\), \(p\in\mathbb Z^d\), have heat multiplier \(b_p=e^{-Q(p)}\), where \(Q\) is an arbitrary positive definite quadratic form and \(D\) its symmetric bilinear form. Compare with a finite or countable reversible stationary chain on positive masses, with bounded observed functions, unit and restricted transition. One unital isometry is used throughout. No products at the same instant are measured.

## 1. Answer

Let \(m\ge2,\ q=\lfloor m/2\rfloor\). Use only words through \(m\) factors with strictly positive gaps. The lower bounds below require just the gaps 1 and 2, even just unit gaps through \(2q+1\) factors if constants are inserted. Denote graph balls in the transition support by \(B_R(x)\), in numbers of edges. For every nondecreasing positive \(L\) with \(L(1)=1\) put
\[
          S_q(L)=\sum_{0\le j\le\lfloor\log_2 q\rfloor}
                                      \frac{1}{L(2^j)} .
\]

**Theorem FP1.** Uniformly for every such \(L\) and every matched model,
\[
 \boxed{\displaystyle
        \sup_{\substack{x\\1\le R\le q,\ R\ {\rm integer}}}
          \frac{|B_R(x)|}{R^d L(R)}
                          \ge c_d S_q(L).}                 \tag{FP1}
\]
Also \(|B_R(x)|\ge c_d R^d\) at every \(x\) for \(1\le R\le q\). No information beyond the finite horizon, bound on the masses, spectral completeness, or control of balls beyond radius \(q\) is required. If the supremum is infinite the first assertion is immediate.

Together with the [upper construction](finite_positive_upper.md) this gives the optimal uniform envelope constant up to factors independent of \(q,L\), and a sharp Euclidean placement law. For \(a\)-separated sites in \(\mathbb R^n\) with maximum jump \(Ja\), one needs
\[
        1+J\ \ge\ c_{d,n}
        \begin{cases}
            q^{d/n-1},&n<d,\\
            (1+\log q)^{1/d},&n=d,\\
            1,&n>d .
        \end{cases}                                         \tag{FP2}
\]
Indeed \(|B_R(x)|\le(1+2JR)^n\) by packing. At \(n<d\) use the every-center estimate at \(q\). At \(n=d\) use (FP1) with \(L=1\). At \(n>d\) a nonconstant band forces a nonloop move. For the square four-torus at the critical Euclidean dimension, one fixed range \(J\) forces \(m\le\exp[C(1+J)^4]\), and the matching order of the exponent is attainable. In general taking \(L(R)=R^\epsilon,\ 0<\epsilon\le1\), gives the optimum constant of order \(\min(1+\log q,1/\epsilon)\). For \(L(R)=1+\log R\) it is of order \(1+\log(1+\log q)\). These describe finite resolution versions of [GE](growth_max_envelopes.md).

The key improvement over a direct visibility count is local **linear independence**. A site can carry many frequencies. Once their number is controlled, short linear functionals isolate them individually. A partition then counts all frequencies inside the same cell at their full linear dimension without paying the support bound as a multiplicative loss.

## 2. Finite propagation identities

Write \(g_s\) for the transported letters indexed by \(s=0,\pm e_1,\ldots,\pm e_d\). For a walk of \(l\le q\) letters with partial sums \(v_j=\sum_{i\le j}s_i\), form
\[
        \left(\prod_{j=1}^l b_{v_j}\right)^{-1}
                     PM_{g_{s_l}}\cdots PM_{g_{s_1}}1 .
\]
In the smooth model this is \(\chi_{v_l}\). The Gram matrix of all these vectors is known exactly. Pairing two positive lengths joins their free ends across a gap of 2 by reversibility, with all other gaps 1. For a constant vector at one end use stationarity. Thus the displayed vector depends only on \(p=v_l\) and gives orthonormal \(f_p\) for \(|p|_1\le q\), with \(f_0=1\). Throughout,
\[
                 PM_{g_s}f_p=b_{p+s} f_{p+s}
                    \qquad(|p|_1\le q-1).                       \tag{FP3}
\]
Use a shortest representation before appending the letter. The letter \(s=0\) is allowed. Equalities at all sites follow from positive masses. There is no assertion \(f_{p+s}=g_s f_p\).

Let \(I_p=\{x:f_p(x)\ne0\}\). For \(|p|_1\le q-1\), every site is within \(|p|_1\) steps of \(I_p\). Starting with \(I_0\), use (FP3) with input \(f_{u+s}\) and letter \(-s\) to find a neighbor in \(I_{u+s}\) of every site of \(I_u\) along a shortest frequency walk.

We use evaluations of products of the operators \(PM_{g_s}\) as linear functionals on the atomic space. An evaluation after \(N\) letters at \(x\) is supported in \(B_N(x)\), and for inputs \(f_p\) with \(|p|_1+N\le q\) its value is
\[
       \exp\!\left[-\sum_{j=1}^N Q(v_j)\right]
         e^{-NQ(p)}\,z(p)^{\sum_{j=1}^N v_j} f_{p+v_N}(x),
       \qquad z(p)_i=e^{-2D(p,e_i)} .                           \tag{FP4}
\]
The vectors \(z(p)\) are distinct. For walks returning to zero one can realize every exponent vector in \([-t^2,t^2]^d\) using exactly \(2dt\) letters, \(t\) a positive integer. In \(\sum_j v_j\) the letter weights run from \(2dt\) down to 1. Assign a block of \(2t\) consecutive weights to each axis, pair the extremes in succession and place opposite signs or two zeros. This gives all signed sums of \(1,3,\ldots,2t-1\) with coefficients \(-1,0,1\), covering the whole interval by induction. Thus linear combinations of the functionals in (FP4) with zero endpoint give
\[
                 e^{-NQ(p)} F(z(p)) f_p(x)                     \tag{FP5}
\]
for arbitrary Laurent polynomials with individual exponents bounded by \(t^2\). The path-dependent scalar in (FP4) is removed separately in each summand. This is a statement of exact rank, with no stability assertion.

## 3. Two finite interpolation bounds

We record the version of [C6](../reconstruction_20261226/dimension_count_flat.md) needed with a finite frequency reserve. Put \(\mathcal S_x=\{p:|p|_1\le\lfloor q/2\rfloor,\ f_p(x)\ne0\}\). If \(k\ge1,\ (4d+2)k\le q/2\) and \(\mathcal S_x\) contains \(J\le k\) points \(p_i\) separated by pairwise sup-distances \(>4k\), then
\[
                 |B_{(4d+1)k}(x)|\ge J\,V_d(k),\qquad
                 V_d(k)=\#\{v:|v|_1\le k\}\ge c_d k^d .         \tag{FP6}
\]
For the special choice \(J=1,\ p_1=0\), the same argument works when the displayed reserve condition holds even if \(\mathcal S_x\) is otherwise empty. Taking \(k\) a fixed small fraction of \(R\), or using one site at bounded radii, proves the every-center assertion.

Here are details of the rank count. On \(p_i+[-2k,2k]^d\), Laurent monomials of exponent range \([-2k,2k]^d\) interpolate arbitrary data in the nodes \(z(p)\). Index the monomials by negatives of the cube offsets. After a nonzero column rescaling the matrix is \(\exp(2D(u,v))\) on the offsets. It is strictly positive definite by the power series of the exponential. A zero quadratic form would give a dependence of every tensor power of the points after an invertible linear change, contradicted by polynomial interpolation at finitely many distinct points. Take a cardinal polynomial at \(p_i\) on this cube. For each other cube multiply by a factor vanishing on that cube but not at \(p_i\). Such a factor is a cardinal polynomial of the other cube nonzero at \(p_i\), times a coordinate difference vanishing at its distinguished node. Some such cardinal polynomial is nonzero at \(p_i\) because their sum is 1 identically. The product \(F_i\), normalized to equal 1 at \(p_i\), has exponents of absolute value at most \(J(2k+1)\le4k^2\). All other points of the union of cubes are killed.

For every \(|v|_1\le k\) first shift by \(-v\) in \(k\) letters, padding with the unit. Then apply (FP5) at \(x\) with \(t=2k,\ F=F_i\). Test on all inputs \(f_{p_j+w}\) with \(|w|_1\le k\). The polynomial is evaluated at \(z(p_j+w-v)\), so the result is zero except when \(i=j,\ w=v\), when it is nonzero. The input and the path length together fit the reserve. There are \(JV_d(k)\) independent functionals supported on the stated ball, proving (FP6).

In particular, if the upper volume bound at that radius is strictly below \(k V_d(k)\), a maximal separated subset gives
\[
                 |\mathcal S_x|\le T:= k(8k+1)^d
                            \qquad\text{at every }x .             \tag{FP7}
\]
Conversely this **cardinality** bound supplies a second, much shorter local test. If \(b=2d\lceil\sqrt T\rceil\le q/2\), at each \(y\in I_p,\ |p|_1\le\lfloor q/2\rfloor\), there exists a linear functional \(D_{y,p}\) supported in \(B_b(y)\) with
\[
                   D_{y,p}(f_v)=\mathbf1_{\{v=p\}}
                                 \quad(|v|_1\le\lfloor q/2\rfloor).
 \tag{FP8}
\]
For each other frequency in \(\mathcal S_y\) choose a coordinate of \(z\) distinguishing it from \(p\), and multiply the corresponding vanishing linear factors. Use (FP5) and normalize at \(p\). This only needs polynomial degree at most \(T-1\). There is no loss from degenerate eigenvalues of the heat step.

## 4. Counting dimensions inside disjoint cells

Write \(V(R)=\sup_x|B_R(x)|\). Assume (FP7)–(FP8) and choose integers \(R,r\) with \(b\le R\), \(8R\le r\le q/2\) and
\[
                (2b/R)(1+\log V(3R))\le1/2 .
 \tag{FP9}
\]
At a fixed center \(o\) we prove
\[
       \sum_{j:\ 4R\le 2^j\le r/2}
                 \frac{2^{dj}}{V(2^{j+1})}
               \le C_d\,\frac{|B_{2r}(o)|}{|B_r(o)|}.            \tag{FP10}
\]
Only the finite balls appearing in the proof need be finite.

Partition \(B_{2r}(o)\) by taking its sites as randomly ordered centers, with one independent radius uniform on the real interval \([R,2R]\), and assigning each site to the first center within that radius. For \(y\in B_{3r/2}(o)\) the whole ball \(B_b(y)\) is in one cell with probability at least \(1/2\). Indeed list the candidate centers in increasing order of distance from \(y\), through radius \(2R+b\). A center of rank \(i\) can be the first to intersect without containing \(B_b(y)\) only for an interval of radii of length at most \(2b\). For an upper bound use the first center within the sampled radius plus \(b\) of \(y\). If its distance is at most the radius minus \(b\), it contains the ball and no earlier center intersects. Otherwise the distance lies in the indicated interval and this center precedes all \(i-1\) closer candidates. Sum \(2b/(Ri)\) and use (FP9).

For each \(x\in B_r(o)\) and each \(p\) with \(2^{j-1}<|p|_1\le2^j\) in the sum, fix a witness \(y=y(x,p)\in I_p\) at distance at most \(2^j\), before choosing the partition. Keep the pair if \(B_b(y)\) lies in one cell. Its survival probability is at least \(1/2\). For a fixed frequency \(p\) and cell with center \(z\), at most \(V(2^{j+1})\) pairs can give that cell, since their starting sites lie within \(2^j+2R\) of \(z\). For each distinct surviving cell-frequency pair take one functional (FP8). In a common cell, these functionals are linearly independent by testing on the \(f_v\). In different cells their supports are disjoint, so **all** selected functionals are independent. There are at most \(|B_{2r}(o)|\) of them. Taking expectations and using at least \(c_d2^{dj}\) frequencies on each dyadic shell proves (FP10). Unlike an incidence bound charging each frequency to one site, this does not divide by \(T\).

## 5. Choosing radii without regularity of the growth envelope

Suppose \(V(R)\le C R^d L(R)\) for \(1\le R\le q\), with \(C\ge1\). Write \(L_j=L(2^j)\) and \(M=\lfloor\log_2 q\rfloor\). Call \(0\le j\le M\) good if \(C L_j<\eta_d 2^j\), where the small fixed \(\eta_d>0\) is specified below. The contribution of all bad indices to \(S_q(L)\) is at most \(2C/\eta_d\).

Let \(j_0,J\) be the first and last good indices if any. Choose \(k=\lfloor 2^{j_0}/(8d+4)\rfloor\). By reducing \(\eta_d\), every good index is large enough for \(k\ge 2^{j_0}/(16d+8)\), and
\[
      V((4d+1)k)\le C 2^{dj_0} L_{j_0}
                      <\eta_d2^{(d+1)j_0}< k V_d(k).
\]
The reserve condition of (FP6) holds. Thus (FP7) applies with \(b\le 2^{A_d(j_0+1)}\) for some fixed \(A_d\), provided \(b\le q/2\) for using (FP8).

Choose a large constant \(A'_d\) so that for every \(l\ge A'_d(j_0+1)\), \(R=2^{l-3}\) satisfies (FP9) whenever \(V(3R)\le 2^{(d+1)l}\), and \(b\le R\). All indices before that threshold cost only \(O_d(C)\) in the sum. Indeed \(j_0-1\) is bad, so \(1/L_i\le C/(\eta_d2^{j_0-1})\) for \(i\ge j_0\), by monotonicity. If there is no later good index we are done.

Take the first good \(l\ge A'_d(j_0+1)\). The sum through \(l-1\) is \(O_d(C)\) since the intervening indices are bad. If \(l>J/16\), the sum through \(J\) is also \(O_d(C)\): when \(l\) is the first integer at the threshold use the preceding bound from \(j_0-1\) for at most \(16l\) terms, otherwise use the bad index \(l-1\). Indices after \(J\) are bad. In the remaining case \(l\le J/16\), take \(R=2^{l-3}\). Goodness of \(l\) gives the asserted volume bound for (FP9), and \(b\le R\le q/2\).

At any fixed \(o\) some integer \(s\) between \(J/2\) and \(3J/4\) has
\[
                |B_{2^{s+1}}(o)|/|B_{2^s}(o)|\le2^{8(d+1)} .
\]
Otherwise multiplication of the ratios exceeds the bound \(V(2^J)\le2^{(d+1)J}\). The constants above can be chosen so \(J\ge32\) in this case. Apply (FP10) with \(r=2^s\) to obtain \(\sum_{i=l}^s 1/L_i\le C_d C\). Indeed the shell range contains \(j=l-1,\ldots,s-1\). The rest through \(J\) is bounded by a fixed multiple of this sum by monotonicity, since \(l\le J/16,\ s\ge J/2\). Adding all remaining bad indices proves \(S_q(L)\le C'_d C\), as required.

The constants in the two directions of the envelope test need not be equal. The lower direction here is independent of the time and the cometric, though some individual linear functionals can be very poorly conditioned. Neither the rank argument nor the finite partition replaces exact observations by approximate ones.

## 6. A directly computable test at the critical Euclidean dimension

There is a simpler quantitative version for \(\mathbb R^d\) using physical cubes instead of the general graph partition. Measure distance in units of \(a\), so distinct sites have distance at least one, the maximum jump is \(J\ge1\), and the support can be finite or countable. Put \(\omega_d=\pi^{d/2}/\Gamma(1+d/2)\). Write
\[
   P_d(x)=(1+2x)^d,\qquad
   P_d^{\rm grid}(x)=\omega_d(x+\sqrt d/2)^d .
\]
Either the first packing upper bound or, on any subset of the ordinary integer grid, the second may be used. The second follows by surrounding the sites by disjoint unit cubes. Write \(P_*\) for the chosen bound.

**Corollary FP1a.** Choose any integer \(k\ge1\) with
\[
      k V_d(k)>P_*((4d+1)J k),\quad
      T=k(8k+1)^d,\quad b=2d\lceil\sqrt T\rceil .
\]
Whenever \(q\ge\max(2(4d+2)k,\,2b)\), one necessarily has, for every \(L>2Jb\),
\[
 \boxed{\displaystyle
    \left(1-\frac{2Jb}{L}\right)^d
        \sum_{s=1}^{\lfloor q/2\rfloor}
          \frac{\displaystyle\sum_{i=1}^d
                    2^i {d\choose i}{s-1\choose i-1}}
               {P_*(Js+\sqrt d\,L/2)}\le1 .}                    \tag{FP1a}
\]
Thus a finite integer sum suffices for an inverse order obstruction without unknown comparison constants. The \(k\) condition is always attainable since \(V_d(k)=\sum_i2^i{d\choose i}{k\choose i}\). These counts follow by choosing the nonzero coordinates, their signs and the positive parts of an integer composition.

**Proof.** Apply (FP6)–(FP8). Partition physical space into half-open axis-aligned cubes of side \(L\) with a uniform random shift modulo the cube. For any \(y\), the probability that the cube at \(y\) contains \(B_b(y)\) is at least \((1-2Jb/L)^d\), by retaining the full coordinate margin \(Jb\). For a starting site \(x\) and \(|p|_1=s\) fix a witness \(y\in I_p\) within \(s\) graph steps before shifting. For a fixed cube and \(p\), all starts with witness in that cube are within distance \(Js+\sqrt d\,L/2\) of its physical center. Hence at most the displayed denominator many starts can correspond to that successful cube-frequency pair. As in (FP10), each distinct successful pair supplies one independent local functional. Taking all starting sites and dividing by their count proves (FP1a) in the finite case.

For the countable case take starts in a physical cube \([-R,R]^d\) centered after translating one site to the origin. All the functionals counted are supported in \([-R-A,R+A]^d\), \(A=J(q+b)\). For the fixed model and finite \(q\), there are arbitrarily large \(R\) with the ratio of site counts in these cubes arbitrarily close to one. Otherwise iterating the enlargement by \(A\) gives exponential growth, contradicting Euclidean packing. Dividing by the starting count and using those radii gives the identical inequality. Only the spatial counting proof uses this observation on the same infinite set.

**Leading lower coefficient.** For arbitrary models of increasing \(q\), the dimensionless range necessarily satisfies
\[
       \liminf\frac{J^d}{\log q}\ge
        \begin{cases}
         1/(d-1)!,&\text{unit-separated placements},\\[2pt]
         2^d/(\omega_d(d-1)!),&\text{integer lattice placements}.
        \end{cases}
\]
Indeed take \(k=O_d((1+J)^d)\) satisfying the stated condition by the inscribed integer cube in \(V_d(k)\); then \(b\) is bounded by a fixed polynomial in \(1+J\). On any subsequence with \(J^d/\log q\) bounded, the horizon requirements hold eventually. For \(0<\epsilon<1/4\) take \(L=2Jb/\epsilon\) and discard terms \(s<C_d b/\epsilon^2\). The denominator on the remaining range is at most \(c_*(1+\epsilon)^d (Js)^d\), with \(c_*=2^d\) or \(\omega_d\), respectively. The \(i=d\) numerator alone is at least \(2^d(1-\epsilon)^{d-1}s^{d-1}/(d-1)!\). The remaining harmonic sum is \(\log q-O_{d,\epsilon}(1+\log(1+J))\). Substitute and then decrease \(\epsilon\) to zero. For \(d=4\) the integer-grid lower coefficient is \(16/(3\pi^2)\). The upper construction gives matching growth order, without claiming these numerical coefficients are optimal.
