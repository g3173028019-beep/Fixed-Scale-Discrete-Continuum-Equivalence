# A fixed moving alphabet can have an absolutely continuous logarithmic component

**Theorem XV.** In any integer dimension \(m\ge2\), including \(m=13\), there are finite, real symmetric, strictly positive definite stochastic matrices \(P_R\) along a sequence \(R\to\infty\) with the following properties.

* The sites are the points of a side-\(R\) integer cube with a fixed number of atoms over each point. The support includes all pairs over equal or neighboring points and has a fixed jump bound. In particular the degrees are bounded, the sizes are \(\asymp R^m\) and the support balls have uniform two-sided growth \(r^m\) from \(1\) to the diameter.
* There is a bound depending only on \(m\) and the construction on the number of distinct transition values in \(P_R\), independent of \(R\). In fact the entries are selected from a fixed finite list of functions of \(R\).
* The empirical law of
\[
                     -R^{-2}\log\lambda_i(P_R)
\]
  converges and its restriction to \((8,10)\) is nonzero with bounded Lebesgue density. All eigenvalues here are positive. The opposite sign convention just reflects the laws.
* There are constants \(c,c'>0\) such that for every sufficiently large \(R\), after omitting **any** list of at most \(c(R/(1+\sqrt W))^{1/8}\) logarithmic windows of width at most \(W\), at least \(c'R^m\) eigenvalues of \(P_R\) in \((e^{-10R^2},e^{-8R^2})\) remain, for every \(W\ge0\).

Thus a pure atomicity assertion for fixed moving alphabets and polynomial growth is false. Even the dispersion in [EWA](end_windows.md) is compatible with a bounded number of transition values. The example is a finite graph sequence. It makes no claim of a reached torus isometry or of a single stationary comparison on all scales. The common-parameter obstructions [MAW and MAC](end_review_windows.md) require stronger algebraic control on the values.

## 1. A finite list of costs with successively finer signed sums

Let \(0<\theta<1/2\) solve
\[
                             \theta^6+2\theta-1=0.
\]
One has \(\theta>0.49\) by substitution. All six complex roots have magnitude below \(\rho=1.3\). Indeed \(r^6>2r+1\) at \(r=1.3\) and for all larger \(r\). There is no repeated root, since a common root with the derivative would have to satisfy both \(x^5=-1/3\) and \(5x/3=1\). Reducing \(X^j\) modulo the monic polynomial gives an integer polynomial of degree at most five. Its coefficients are \(O(\rho^j)\) by interpolation on the six distinct roots, where its values are the \(j\)-th powers of those roots.

Fix \(2\theta<q<1\) and an integer \(M>2/(1-q)\). Put
\[
          c_j=\frac{\theta^j}{M}
                   \left\lfloor M(1+q^j/2)(2\theta)^{-j}\right\rfloor,
                       \qquad j\ge1 .
\]
Then \(1+q^j/2-(2\theta)^j/M\le2^j c_j\le1+q^j/2\). Thus \(2^j c_j\) is strictly decreasing to 1, \(c_1<3/4\), and \(0<c_{j+1}<c_j/2\). Moreover \(c_j\) is a sum of \(O((\rho/(2\theta))^j)\) signed terms with magnitudes in \(\{\theta^a/M:0\le a\le5\}\), where \(\rho/(2\theta)<\sqrt2\). Order these terms with running sums in \([-1,1]\). While both signs remain, take a positive term whenever the running sum is nonpositive and a negative term otherwise. The remaining one-sign tail is monotone to \(c_j\in(0,1)\).

An edge of cost \(a\) will have weight \(t^{a/2}\), where \(0<t<1\) and eventually \(t=e^{-R^2}\). The only edge costs needed are \(0,4\) and the six fixed positive numbers above. The signed sums will be implemented by elimination along paths.

## 2. Rooted trees and exact determinant estimates

Let \(A\) be the weighted adjacency of a finite rooted tree with these edges and zero diagonal. Put \(y=t^s\), \(s\ge0\). The determinant \(\det(yI+\mathrm i A)\) is a sum of positive monomials in \(t\), one per matching of the tree. An unmatched vertex contributes \(t^s\) and a matched edge contributes \(t^a\). This follows by permutation expansion, since the only nontrivial cycles in a contributing permutation are disjoint edge transpositions. Denote the least exponent by \(L(s)\). With \(n\) vertices there are at most \(2^n\) matchings, so
\[
               \left|-\frac{\log\det(yI+\mathrm i A)}{|\log t|}
                         -L(s)\right|\le \frac{n\log 2}{|\log t|}.
                        \tag{XV1}
\]
In particular this estimate does not require distinct exponents to have separated numerical magnitudes.

The elimination pivot at a vertex with child pivots \(d_i\) is
\[
                         d=y+\sum_i t^{a_i}/d_i .
\]
All pivots are positive for real \(t\in(0,1)\), and their product is the determinant. If \(h_i\) are their leading exponents at \(t\downarrow0\) for the fixed finite tree and fixed \(s\), the parent exponent is
\[
                         h=\min\{s,\ \min_i(a_i-h_i)\}.
                        \tag{XV2}
\]
The leaf exponent is \(s\). Absence of cancellation proves that \(L(s)\) equals the sum of all pivot exponents. For all \(s\ge0\), every pivot exponent lies in \([-s,s]\) by induction. We use (XV2) to compute \(L\) exactly and (XV1) to control the simultaneous size and parameter limit.

## 3. A branching recurrence

Let \(C\) be a fixed sufficiently large multiple of four and put
\[
                          D_j=C\,2^{\lceil j/2\rceil}/4 .
\]
These lengths are even for \(j\ge1\). At stage zero take a three-vertex path with costs \(4,0\) in order from the leaf to the root. At stage \(j\ge1\) take two copies of the preceding tree and join their roots to a new root by separate paths. The left path has length \(D_j\), all costs zero. The right path has length \(D_j+1\), with the following costs from the child towards the new root.

1. Begin with a zero cost.
2. For each signed term from Section 1, append the pair \(0,a\) for \(+a\), or \(a,0\) for \(-a\).
3. Pad the remaining length with zero pairs.

One choice of \(C\) suffices for every \(j\) because \(\rho/(2\theta)<\sqrt2\). Write \(A_j,L_j,h_j,n_j\) for the adjacency, the least determinant exponent, the root exponent and the number of vertices. The maximum degree is three and \(n_j=2n_{j-1}+2D_j\), so \(n_j/2^j\) has a finite positive limit.

For \(4\le s\le5\), write \(x=s-4\). At stage zero the three exponents in order are \(s,4-s,s-4\), giving \(h_0=x\) and \(L_0=4+x\). On paths the update for one edge, when below the cutoff \(s\), is \(h\mapsto a-h\). Two edges \(0,a\) therefore add \(a\) and the reverse pair subtracts it. The two paths into the new root supply respectively \(h_{j-1}\) and \(c_j-h_{j-1}\). More precisely, the last edge on each path supplies the corresponding term inside the minimum (XV2). Hence
\[
                         h_j=\min(h_{j-1},c_j-h_{j-1}).
                         \tag{XV3}
\]
No truncation is missed. The recurrence keeps \(|h_j|\le1\), the partial sums of signed terms are bounded by one, and even the intermediate exponents have modulus at most three. All are below \(s\).

The left path has an odd number of intermediate vertices, contributing \(-h_{j-1}\) in total. The right path has an even number. The sum of each consecutive pair of its intermediate exponents is the cost of the second edge, independent of \(x\). Thus, with a constant \(b_j\) independent of \(s\) on this interval,
\[
                  L_j=2L_{j-1}-h_{j-1}+h_j+b_j .
                         \tag{XV4}
\]
For future use, on the whole interval \(0\le s\le6\), even where (XV3) need not hold, one has
\[
                    |L_j(s)-2L_{j-1}(s)|\le 12D_j,
\]
by counting the new vertices and using \(|h|\le s\) for every pivot. Consequently \(L_j/2^j\) converges uniformly there.

## 4. The limiting density on an interval

Take distributional derivatives in \(s\) on \(4<s<5\). For \(j\ge1\) let \(E_j\subset(0,1)\) be the solutions of \(h_{j-1}(4+x)=c_j/2\). Then
\[
                  -L_j''=2\sum_{x\in E_j}\delta_{4+x}.
                         \tag{XV5}
\]
To verify the sets and the derivative, start with the interval \([0,c_1]\) at level one. Replace each level-\(j\) interval of length \(c_j\) by its two end subintervals of length \(c_{j+1}\). These are disjoint by Section 1. On each level-\(j\) interval, \(h_{j-1}\) runs affinely from \(0\) to \(c_j\) or conversely. The function \(h_j\) given by (XV3) is the distance to the nearer endpoint there. Outside the union of the level-\(j\) intervals it is nonpositive. Indeed in a new gap the preceding function exceeds \(c_j\), and any preceding negative value remains negative. These facts follow directly by induction, starting with \(h_0=x\). Therefore \(E_j\) consists of the \(2^{j-1}\) interval midpoints.

In detail, every new midpoint creates a derivative jump of \(-2\) in \(h_j\), hence also in \(L_j\), since previous functions are affine nearby. At a midpoint created at level \(i<j\), \(h_i=c_i/2>c_{i+1}\) and \(h_{i+1}=c_{i+1}-h_i<0\) throughout a small neighborhood. There the derivative jump switches to \(+2\) in \(h_{i+1}\) and remains \(+2\) thereafter because all further minima retain that negative value. By (XV4) the derivative jump in \(L_{i+1}\) is \(2(-2)-(-2)+2=0\) and stays zero. There are no other new corners, proving (XV5).

Let \(E\) be the intersection of the decreasing interval unions. Its Lebesgue measure is
\[
                        |E|=\lim_j 2^{j-1}c_j=1/2.
\]
The uniform probability on \(E_j\) converges to \(2\mathbf1_E(x)\,dx\). Indeed normalized Lebesgue measure on the level-\(j\) intervals has the same mass per interval, the mesh tends to zero, and the normalized restrictions converge by dominated convergence. Thus \(-2^{-j} L_j''\) converges on \((4,5)\) to the probability on \(4+E\) with density \(2\mathbf1_E(s-4)\). The strictly decreasing factors \(2^j c_j\) with positive limit are important here. Replacing \(c_j\) by \(\theta^j\) alone also gives a nonatomic limit, but on a set of measure zero.

## 5. Real spectral magnitudes at the simultaneous scale

Use even stages \(k\to\infty\), \(R=C2^{k/2}\), and \(t=e^{-R^2}\). For the eigenvalues \(\lambda_i\) of \(A_k\), set \(a_i=-R^{-2}\log|\lambda_i|\), taking \(a_i=+\infty\) at zero. For real \(s\) define
\[
                 Z_k(s)=2^{-k}\sum_{i=1}^{n_k}\min(s,a_i).
\]
The absolute eigenvalue factors in the determinant are \((t^{2s}+\lambda_i^2)^{1/2}\). Comparing each to the larger summand after taking the square root, and then applying (XV1), gives
\[
                 \sup_{0\le s\le6}
                    |Z_k(s)-2^{-k}L_k(s)|\le C_0/R^2 .
                         \tag{XV6}
\]
Here and below constants do not depend on \(k\). This estimate avoids exchanging a fixed-matrix valuation asymptotic with a growing-matrix spectral limit.

The measures \(2^{-k}\sum_i\delta_{\min(6,a_i)}\) converge weakly. In fact \(\|A_k\|\le3\) by the row sums, so negative \(a_i\) are at worst \(-R^{-2}\log 3\). Any subsequential limit is supported on \([0,6]\), with common mass \(\lim n_k/2^k\). Uniform convergence of \(Z_k\) on \([0,6]\) gives identical integrals of \(\min(s,a)\) for all such limits. These functions together with the total mass determine a measure there, since their right derivatives give the strict upper tails. On \((4,5)\), distributional differentiation of (XV6) and (XV5) gives exactly the density \(2\mathbf1_E(s-4)\) for the limiting measure.

We record a uniform bound on smaller intervals. For any closed interval \(I\) inside \((4,5)\) whose distance to the endpoints is more than \(1/R\),
\[
                    2^{-k}\#\{i:a_i\in I\}
                           \le C_1(|I|+1/R).
                         \tag{XV7}
\]
Use a continuous piecewise linear majorant of \(\mathbf1_I\), equal to one on \(I\) and tapering to zero over distance \(1/R\) on both sides. Its second derivative has total variation at most \(4R\). Testing \(-Z_k''\) with this function costs \(O(1/R)\) in (XV6), by integration by parts, which also follows by taking finite differences at the corners. By (XV5) the comparison measure is uniform on the midpoints of disjoint intervals of length \(c_k\ge 2^{-k}\). It charges the enlarged interval by at most \(C(|I|+1/R+2^{-k})\), proving (XV7).

## 6. Uniform placement and stochastic completion

First place the stage-\(k\) tree over the integer square \([0,R)^2\). Split the square in half along one axis, then the other, and continue alternating down to squares of side \(C\). A level-\(j\) rectangle has long side \(C2^{\lceil j/2\rceil}\), split along that side, with a fixed convention at ties. Put its branch vertex at its center and the two child vertices at the centers of the two children. The center segments have lattice length exactly \(D_j\). Each left connecting path uses the consecutive lattice points of its segment. For the right connecting path use one extra vertex over the child endpoint so that one step stays at the same location. The stage-zero path uses three atoms at its leaf-square center.

This placement has uniformly bounded multiplicity. At one level the interiors of the rectangles are disjoint and the two center segments in each meet only at the parent. At different levels with the same segment orientation, the fixed transverse coordinates are centers of dyadic intervals of different lengths. They cannot agree, since such a center is an odd multiple of half the interval length. There are only two orientations, with a bounded number of extra vertices per endpoint. Thus a constant \(B\) of slots per square site suffices. For \(m>2\) repeat this tree independently on every slice with the last \(m-2\) coordinates fixed. Write \(A\) for the direct sum of their weighted adjacencies, padding unused slots with zeros throughout the integer cube. Every nonzero entry is over equal or nearest-neighbor locations. There are \(B R^m\) slots and \(R^{m-2}\) trees.

Choose a diagonal sign matrix \(J\) from the tree bipartitions, with either sign on unused slots. Then \(JA=-AJ\), and
\[
                         (A+t^6 J)^2=A^2+t^{12} I .
\]
The small diagonal lifts all zero magnitudes, without cancellation. Let \(B_0\) be a symmetric stochastic matrix on the slots with one fixed positive entry \(\zeta\) for every distinct pair over equal or nearest-neighbor locations, zero for more distant locations and diagonal filled to one. Take \(\zeta>0\) small so the holding probability is at least \(3/4\). Then its spectrum lies in \([1/2,1]\), and it has only finitely many possible entry values depending on \(m,B\).

Double each slot into signs \(\epsilon=\pm1\). For a fixed \(0<\gamma<\min(\zeta,1/8)\) put
\[
       S_{(u,\epsilon),(v,\epsilon')}
          =\tfrac12\left((B_0)_{uv}
                         +\epsilon\epsilon'\gamma(A+t^6 J)_{uv}\right),
               \qquad   P_R=S^2 .
                         \tag{XV8}
\]
The kernel \(S\) is symmetric, stochastic by summing over the two destination signs, and strictly positive on all pairs over equal or neighboring locations. Elsewhere it vanishes. On the equal-sign and opposite-sign subspaces its two blocks are respectively \(B_0\) and \(\gamma(A+t^6J)\). Thus \(P_R\) is symmetric stochastic, strictly positive definite and has uniform stationary probability. Its support still contains all nearest-neighbor and same-location pairs by holding, and moves by at most two lattice steps. The number of possible entries is uniformly bounded, since \(S\) uses a fixed finite list and each entry of \(S^2\) is a sum of boundedly many products from the list. This also gives the claimed volume bounds by comparison to cube balls. If literal distinct grid addresses are wanted, dilate the integer locations by \(2B\) and use disjoint first-coordinate offsets for the slots and signs.

## 7. Limiting law and the quantitative windows

The \(B_0^2\) sector contributes a limiting atom at zero in logarithmic coordinates. In the other sector, zero padding contributes at 12, while for a tree eigenvalue \(\lambda_i\),
\[
             -R^{-2}\log\big(\gamma^2(\lambda_i^2+t^{12})\big)
                        =2\min(a_i,6)+O(R^{-2})
\]
uniformly, including zero. Since \(R^2=C^2 2^k\), the normalized contribution of all trees is exactly the stage measure of Section 5 multiplied by \(1/(2BC^2)\) and transformed as above. The padding fraction converges by the convergence of \(n_k/2^k\). This proves weak convergence of the full empirical laws and identifies their restriction to \((8,10)\) as
\[
                        \frac{1}{2BC^2}
                            \mathbf1_E(z/2-4)\,dz .
\]
In particular it is absolutely continuous there with strictly positive total mass.

Choose a fixed compact subinterval of \((8,10)\) having positive mass. Within that interval, a logarithmic window of width \(W\) corresponds to an interval of the \(a_i\) of length \(O((W+1)/R^2)\), after allowing for the uniform logarithmic error. The fixed compact interval keeps the tested \(a_i\) away from 4 and 5. By (XV7) the empirical mass removed by a single window there is at most
\[
                         C_2\left(W/R^2+1/R\right).
\]
For \(0\le W\le R^2\), multiplying this bound by \(c(R/(1+\sqrt W))^{1/8}\) costs at most a fixed constant times \(c\). Take \(c>0\) sufficiently small compared to the compact interval's mass. For \(W>R^2\) and \(c<1\) the list must be empty. This proves the final assertion and completes Theorem XV. \(\square\)

The construction encodes a bounded list of independent nonintegral logarithmic costs in local transitions. Long paths create the much finer signed differences in (XV3), while the intervening vertices remain a summable overhead per binary leaf. A proof excluding moving alphabets for exact torus comparisons would have to use information beyond the uniform volume bound, reversibility, positivity and the window counts in EWA.
