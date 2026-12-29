# Independent review of XV and its behavior on smaller balls

[Theorem XV](extended_values.md) passes this review. The determinant folds, limiting density, simultaneous spectral limit and finite stochastic completion are valid. The example also gives a uniform dispersion statement on **every growing support ball** inside the same finite matrix, with the ambient logarithmic scale \(R^2\). There is a genuine distinction between a one-sided threshold on a smaller ball and a two-sided window at that ball's own scale. Sections 4–5 below give proofs for both. The construction remains a sequence of finite stochastic matrices without a reached torus isometry.

## 1. The algebraic costs

The polynomial \(f(X)=X^6+2X-1\) increases on the positive half-line, with \(f(0.49)<0<f(1/2)\). A common zero of \(f,f'\) would satisfy \(X^5=-1/3\) and \(5X/3=1\), which are incompatible. The modulus bound follows from \(1.3^6>2(1.3)+1\) and monotonicity of \(r^6-2r-1\) for \(r\ge1.3\). Interpolation on the six fixed distinct roots bounds the coefficients of the integral remainder of \(X^j\) modulo \(f\) by \(O(1.3^j)\).

The six numbers \(\theta^a/M\), \(0\le a\le5\), are indeed linearly independent over \(\mathbb Q\), if the closing sentence is intended to include that assertion. Here is a short certificate. Modulo three, \(f=X^6-X-1\). The remainders of \(X^9-X\) and \(X^{27}-X\) are respectively
\[
 r_2=X^4+X^3-X,\qquad r_3=X^4+X^3+X^2+X+1 .
\]
In the quotient ring modulo this \(f\),
\[
 (-X^5+X^4+X^3-X^2-X)r_2=1,\qquad (X^2-X)r_3=1 .
\]
Thus the reduction has no irreducible factor of degree one, two or three, since the roots of such a factor in its finite field satisfy \(X^9=X\) or \(X^{27}=X\). A reducible sextic must have a factor of degree at most three. This proves irreducibility over \(\mathbb Q\) by monicity. The additional integral cost \(4\) is of course dependent on \(1/M\). The construction itself only needs the integral remainders and their size bound.

Writing \(a_j=2^j c_j\), the floor estimate gives
\[
 a_j-a_{j+1}\ge (1-q)q^j/2-(2\theta)^j/M>0 .
\]
Hence \(a_j\downarrow1\) strictly, \(c_1<3/4\) and \(2c_{j+1}<c_j\). Multiplying the remainder coefficients by the integer in the floor costs \(O((2\theta)^{-j})\), giving \(O((1.3/(2\theta))^j)\) signed summands. The ratio is less than \(\sqrt2\) already at the lower bound \(0.49\). The greedy signed ordering stays within \([-1,1]\) until one sign is exhausted, after which the partial sums are monotone to \(c_j\). Thus one fixed multiple of four \(C\) accommodates every path length, including the integer padding.

## 2. Determinants, folds and the positive-measure limit

In \(\det(yI+\mathrm i A)\), a matched edge contributes \(+t^a\) because the transposition sign cancels \(\mathrm i^2\). Longer cycles are impossible. The number of matchings is at most \(2^{n-1}\). This gives (XV1) directly, with no denominator or gap estimate. The Schur complement at a parent adds \(t^{a_i}/d_i\) for each child, so positivity gives the minimum of exponents even at ties. The pivot bound \([-s,s]\) follows by induction for nonnegative costs.

On \(4\le s\le5\) the stage-zero exponent sum is \(s=4+x\) and the last pivot exponent is \(x\). For a child exponent \(h\) the left path supplies \(h\) at the final edge, since its length is even. The right starts at \(-h\) after the first zero edge and its successive pairs add the signed costs. At completed pairs the absolute value is at most two and in between at most three, leaving the cap \(s\) inactive. The right path supplies \(c_j-h\). The parent minimum stays in \([-1,1]\) since \(|h|\le1\) and \(c_j>0\). The left path's \(D_j-1\) intermediate vertices sum to \(-h\), and the right path's \(D_j\) intermediate vertices have successive pairs summing to the cost of their second edge. This gives (XV3)–(XV4) with no endpoint double counting. Exactly \(2D_j\) vertices are added to the two copies. Therefore \(n_j/2^j\) converges, and the uniform tail estimate for \(2^{-j}L_j\) follows from \(\sum_j D_j/2^j<\infty\).

At each new midpoint the derivative of \(h_j\) jumps by \(-2\). At an earlier midpoint of generation \(i\), the inequality \(c_i/2>c_{i+1}\) makes \(h_{i+1}=c_{i+1}-h_i<0\) in a neighborhood. Its derivative jump is \(+2\) and persists in \(h_j\) for all \(j>i\). In \(L_{i+1}\) the jump is \(2(-2)-(-2)+2=0\), and (XV4) keeps it zero. At the endpoints of the level intervals no additional corner is created, since the fold changes branch only at \(h_{j-1}=c_j/2\). This proves the midpoint measure (XV5). The \(2^{j-1}\) disjoint intervals of length \(c_j\) have total length tending to \(1/2\). Uniform midpoint mass differs from normalized Lebesgue mass there by at most the modulus of continuity of a test function at mesh \(c_j\). The decreasing interval indicators converge to \(\mathbf1_E\). The density is consequently \(2\mathbf1_E\) before transforming the logarithmic coordinates.

## 3. Spectral limit, layout and stochasticity

For an individual real eigenvalue the logarithmic error in replacing \(\sqrt{t^{2s}+\lambda^2}\) by the larger of \(t^s,|\lambda|\) is at most \((\log2)/2\). After division by \(2^k R^2\) and summation, the error and (XV1) together are \(O(R^{-2})\). This is a uniform estimate at the simultaneous scale. Capping at six does not alter \(\min(s,a_i)\) for \(s\in[0,6]\). The common limiting mass and the right derivatives of these integrated minima determine all masses, including at zero and six. Distributional differentiation on \((4,5)\) thus gives the asserted continuous part. The tent majorant used in (XV7) has second derivative of total variation at most \(4R\), also for a singleton. The midpoint separation is at least \(c_k\ge2^{-k}\).

In the alternating layout, a segment with fixed orientation has its transverse coordinate at the center of a dyadic interval. At different levels with that orientation these lengths differ by powers of two, and the centers are odd multiples of half the lengths. They cannot coincide. Endpoint repeats and the stage-zero placements have bounded multiplicity. The extra step on the right path uses distinct slots at the same site. Thus the weighted tree adjacency is still a simple tree adjacency on its slots. The bipartite sign matrix anticommutes with it, giving the exact square \(A^2+t^{12}I\). The two sign sectors of \(S\) in (XV8) have the stated matrices, and the strict choice of \(\gamma\) gives positive entries throughout the same-location and nearest-neighbor support. The number of products in each entry of \(S^2\) is uniformly bounded. Positivity of the diagonal in \(S\) and of all the indicated incident edges gives precisely the cube-distance support used below.

After the coordinate change \(z=2\min(a_i,6)+O(R^{-2})\), the Jacobian cancels the two in the midpoint density. There are \(R^{m-2}\) copies of the stage-\(k\) tree among \(2BR^m\) total signed slots, with \(2^k=R^2/C^2\). The density on \((8,10)\) is therefore \((2BC^2)^{-1}\mathbf1_E(z/2-4)\) as stated. The \(B_0^2\) sector contributes at zero and padding contributes at 12. A compact interior interval of positive limiting mass exists by absolute continuity. The bound in (XV7) costs at most \(O(W/R^2+1/R)\) per window there, which proves the stated EWA count. In fact the total-width refinement below also applies on the whole cube.

## 4. Uniform dispersion inside smaller balls of one fixed matrix

Let \(R=C2^{k/2}\) as in XV. For a support ball of integer radius \(r\ge1\) around any vertex, let \(P_{R,r}\) denote its actual principal matrix. All signs and slots are present at each of its locations. The locations are exactly the points of the cube within \(\ell^1\) distance \(2r\) of the center, because every step of \(S\) has range one with all holds and nearest-neighbor pairs, and \(P_R=S^2\). In particular \(r\le\operatorname{diam}\) implies \(r\le c_mR\). The estimates below are uniform over centers.

**Proposition.** There are fixed \(r_0,c,c'>0\) such that for \(r_0\le r\le\operatorname{diam}\), after omitting **any** union of at most \(c\min(R,r^2)\) logarithmic intervals of total width at most \(cR^2\), at least \(c'r^m\) eigenvalues of \(P_{R,r}\) remain in \((e^{-10R^2},e^{-8R^2})\). In particular this gives the retained-count form of [ED §5](extended_dispersion.md) at every such radius with \(L\le c_1r,\ W\le c_1 r^2\) and the one-sided threshold \(e^{-c_2r^2}\), for suitable fixed positive constants. It makes no claim concerning the reached rank in ED.

**Proof.** Choose an aligned subcube of side \(l=C2^{j/2}\) with \(j\) even, \(l\asymp_m r\), fully inside the ball. For example take the largest allowed side at most \(r/m\) and take the subcube containing the center. This is possible for large \(r\). On each of its \(l^{m-2}\) slices it contains one full stage-\(j\) subtree of the original alternating placement. Each subtree has at most one edge to its parent. The only parameter is still the ambient \(t=e^{-R^2}\).

For this smaller tree, (XV6) holds with \(j\) in place of \(k\) **but the same** \(O(R^{-2})\) error and \(a_i=-R^{-2}\log|\lambda_i(A_j)|\). This follows from the uniform bound on \(n_j/2^j\). Thus on a fixed compact interior log interval \(I_0\subset(8,10)\) with positive limiting density mass, there are at least \(c_0 2^j\) eigenvalues of \(\gamma^2(A_j^2+t^{12}I)\) with rescaled logs in \(I_0\) for every sufficiently large \(j\) and every \(R\ge l\). Indeed along any sequence \(j\to\infty,\ R\ge l\), the uniform convergence and the midpoint argument give the same weak limit there. The tent estimate (XV7) now has the additional midpoint mesh term \(O(2^{-j})\). For an unscaled log window of width \(w\) intersected with the tested portion \(R^2 I_0\), the number removed per tree, divided by \(2^j\), is bounded by
\[
                       C_0\big(w/R^2+1/R+2^{-j}\big).
\]
The fixed interior interval keeps the tested preimages away from 4 and 5. Since \(2^{-j}=C^2/l^2\), summing over the proposed windows retains a fixed positive fraction for small \(c\).

To transfer this estimate to the principal matrix, delete the parent edge of each chosen subtree from the full \(A\), giving \(\widetilde A\). This changes \(A\) by rank at most \(2l^{m-2}\), and changes \(A^2\) by rank at most \(4l^{m-2}\) by the difference-of-products identity. Compressing to the ball cannot increase this rank. In the odd sign sector the modified compression contains the indicated \(l^{m-2}\) tree matrices as direct summands. The even sector is unchanged. For \(L\) forbidden intervals, the remaining portion of \(R^2 I_0\) has at most \(L+1\) interval components. Two spectral cuts per component bound the loss by \(8(L+1)l^{m-2}\) by Hermitian rank interlacing. This is a sufficiently small fraction of \(l^m\) after decreasing \(c\) and increasing \(r_0\). This proves the proposition. \(\square\)

The full empirical law on every sequence of such balls with \(r\to\infty\) also has the same weak limit as XV **in the ambient units** \(-R^{-2}\log\lambda\). To see this, tile the ambient cube by aligned cubes of side \(l=C2^{j/2}\) with \(j\) even and \(l\asymp\sqrt r\). Keep those lying entirely in the ball. Partial cubes account for \(O_m(l r^{m-1})\) locations, by counting the \(\ell^1\) shells within distance \(ml\) of radius \(2r\). Each retained cube contains one full stage-\(j\) subtree per slice. Higher-level connector segments in each such base square lie on horizontal or vertical lines with transverse coordinate a multiple of \(l/2\), since their transverse dyadic side length is at least \(l\). Hence they occupy only \(O(l)\) further slots per slice by the fixed multiplicity. Unused slots are diagonal padding in the odd sector. Cutting all parent edges as above costs rank \(O(r^m/l^2)\), and the partial cubes and higher connectors cost at most \(O(l r^{m-1}+r^m/l)=o(r^m)\) in dimension. The normalized odd-sector tree count and padding fraction therefore have the same limits as for the whole cube. The even-sector principal compression has spectrum in \([1/4,1]\) by the global bound on \(B_0^2\). This proves the assertion by spectral cut interlacing.

## 5. The two-sided qualification at the smaller radius

For \(r\to\infty\) with \(r=o(R)\), the preceding conclusion **cannot** be recentered at the smaller scale by merely replacing \(R^2\) with \(r^2\). In fact for any fixed \(0<c_1<c_2\),
\[
       \#\{\lambda(P_{R,r})\in[e^{-c_2 r^2},e^{-c_1r^2}]\}
                                     =O(r^{m-2}).
\]
Let \(A_0\) contain only the zero-cost edges of \(A\), all with weight one. The minimum positive edge cost \(a_*>0\) is fixed. By bounded degree,
\[
     \|A^2+t^{12}I-A_0^2\|
                      \le C e^{-a_* R^2/2}+e^{-12R^2}.
\]
This is \(o(e^{-c_2r^2})\), and the estimate persists on the principal compression. The even sector stays uniformly away from zero. After removing the constant factor \(\gamma^2\) in the odd sector, each counted eigenvalue must correspond by Hermitian eigenvalue perturbation to a **nonzero** eigenvalue of the principal compression of \(A_0^2\), at most \(e^{-c_1 r^2/2}\) for large \(r\). This compressed matrix is positive semidefinite, integral, has norm at most nine and dimension \(O(r^m)\). The product of its nonzero eigenvalues is a positive integer by the characteristic polynomial. Taking logs bounds the number of such small positive eigenvalues by \(O(r^m/r^2)\), proving the claim.

Thus all these subballs can simultaneously have many eigenvalues below the required one-sided thresholds and dispersed across many windows, while their nonzero finite logarithmic mass at their **own** quadratic scale vanishes when \(r=o(R)\). A requirement of tightness away from both zero and infinity at each smaller scale would add information absent from the window-count hypotheses.
