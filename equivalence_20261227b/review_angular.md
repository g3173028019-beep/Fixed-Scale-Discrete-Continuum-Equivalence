# Independent review of angular Fourier directions and transfer across all positive times

**Verdict.** I found no blocking defect in [GEA](five_genuine_angular.md). Equations (X5)–(X7), the distinct row poles, the scale choices at \(d=3\) and the use of one common interpolation parameter list per metric and time all check out. The proof yields a single residual set for all positive times by a compact-interval argument. It does not require one chain to work at more than one time. This audit uses the line-cover and simple-branch continuation arguments of [GE](five_genuine_entropy.md) and the projection calculus of [the horizontal review](review_fourier.md).

## 1. Reference algebra and first variation

For the monomials of total degree at most two, the distinct single powers \(3^j\), their distinct unordered sums including repetitions, and zero are all different by their ternary digits. Their largest exponent is below the degree of the chosen algebraic generator. The affine rational change to the entries of \(G\) is invertible on polynomials of degree through two. This proves the asserted quadratic independence. It also implies the linear independence used to separate energies in the even symmetry subspace, where horizontal frequencies are identified only under simultaneous inversion and angular frequencies have nonnegative representatives.

For \(m=2\), a nonzero symmetric tensor \(u\odot v\) has rank one for dependent vectors, and is indefinite for independent vectors. In higher dimensions its rank is at most two. Thus it cannot be proportional to \(G^{-1}\) for any of the indicated nonzero real vectors. The real algebraic extension in (X1) is adequate. The relative degree of a root of \(x^q-2\) over \(\mathbb Q(G)\) is at least \(q/[\mathbb Q(G):\mathbb Q]\). Consequently the coefficients of the trace-free basis can be selected linearly independent over that field. All the finitely many types of nonzero rational expressions of bounded degree and polynomial input height that are used per row have inverse-polynomial lower bounds, since the number field is fixed. Products over whole groups below incur a larger, explicitly counted loss.

The angular part of the positive Laplacian on a pure angular mode is exactly
\[
       -(1+\alpha H_0)\partial_y^2
                      -\tfrac12\alpha(\partial_yH_0)\partial_y .
\]
The factor \(1/2\) follows from the reciprocal square root of \(1+\alpha H_0\) in the volume density. At \(\alpha=0\) the density is flat for all \(\delta,v\), since the horizontal determinant is constant. The zero-horizontal-average sector is invariant under \(L_z\), even where the horizontal coefficients depend on \(y\), by integrating the horizontal divergence. The angular modes at 1 and 4 therefore cause no ambiguity in the two reduced inverses.

Write \(t_n=\sqrt2\cos(ny)\), \(g_k=\sqrt2\cos(k\cdot x)\), so \(u_{k,n}=g_k t_n\). The contribution of this term of \(H_0\) to \(\mathcal R f_0\) is
\[
     g_k\{(1-n/2)\cos((n-1)y)+(1+n/2)\cos((n+1)y)\}.
\]
The two denominators of the first reduced inverse are \(\Lambda(k)+n^2\mp2n\). Multiplication by \(-2f_0\) and projection onto \(u_{k,n}\) supply precisely the two minus signs in (X5). Their numerator after putting them over a common denominator is \(-2\Lambda(k)\). The other angular degrees of this term and those produced by \(\mathcal R\cos 2y\) are \(n\pm2\) and cannot coincide with any selected multiple of eight. Thus every selected projection amplitude is nonzero with inverse-polynomial size. The zero horizontal average of the density variation also gives the required vanishing of the eigenvalue and normalization derivatives at \(f_0\).

## 2. Mixed entry (X6)

At \(\alpha=0\), a horizontal Fourier transition by frequency \(w\) from \((k,n)\) to \((k',n')\) has directional coefficient \(k'^{\mathsf T}Bk\) times the Fourier coefficient of the perturbation at \(w\). The mixed variation uses \(BG^{-1}B\) and the product of the two perturbations. There is no additional angular derivative of \(M\) in this expression because both matrix indices are horizontal. Each first variation of a selected energy vanishes by the large shifts. All terms parallel to the unperturbed endpoint modes disappear against the zero unperturbed middle matrix element. Its two first derivatives also vanish by horizontal separation. Therefore no derivatives of the two projection amplitudes enter the mixed coefficient.

For a nonzero summand, cancellation of the large horizontal frequencies forces the background index to agree with the test index. The second horizontal coordinate then forces a sum, since the possible differences have size less than \(K\) and the programmed sums exceed \(2K\). This fixes the whole horizontal orientation up to reversal. The angular part requires the sum \(n+r\) with a single unit shift. The alternatives \(H=n+r\pm1\) differ by two, and only the plus case is compatible with the imposed residue modulo eight. The independent horizontal and angular reversals give four orientations. Each endpoint has exponential coefficient \(1/2\), each large shift has coefficient one, and the central \(f_0\) has coefficient \(1/\sqrt2\). This accounts for the factor \(\sqrt2\) on the left of (X6), with no extra factor for equal angular indices.

For the orientation starting at \((k,n)\) and ending at \((-l,-r)\), write \(D,V_*,f\) for the three shifts in the article. Direct enumeration gives the following denominators and kinetic numerators, with the common factor \(1/\sqrt2\) omitted.

| Order | Intermediate energies | Denominator | Numerator |
|---|---|---|---|
| \(D,V_*,f\) | \(A_q,B'_+\) | \(UX\) | \(-d_k z_k\) |
| \(f,D,V_*\) | \(A_+,A_{q+}\) | \(YZ\) | \(-d_k z_k\) |
| \(D,f,V_*\) | \(A_q,A_{q+}\) | \(UZ\) | \(-d_k z_k\) |
| \(V_*,D,f\) | \(B'_{q+},B'_+\) | \(WX\) | \(-d_l z_l\) |
| \(f,V_*,D\) | \(A_+,B'_q\) | \(YV\) | \(-d_l z_l\) |
| \(V_*,f,D\) | \(B'_{q+},B'_q\) | \(WV\) | \(-d_l z_l\) |

Before \(f\) the denominator uses initial energy \(A\), and after \(f\) it uses final energy \(B'\). The direct mixed perturbation acting on either side gives \(-k^{\mathsf T}BG^{-1}Bl\) times \(1/X+1/Y\). Thus the two successive perturbations and the mixed metric derivative yield exactly (X6).

**Finite arithmetic diagnostic.** As an independent check I expanded the endpoint exponential sums, enforced total frequency conservation for every sign choice, and summed the six orders plus both direct orders using exact rational arithmetic. I used
\[
  G=\begin{pmatrix}16&1\\1&17\end{pmatrix},\qquad
  B=\begin{pmatrix}2&1\\1&-2\end{pmatrix},
\]
\[
 I_1=\{33,35\}\times\{36\}\times\{40,48\},\qquad
 I_2=\{37,39\}\times\{50\}\times\{48,56\},
 \qquad q_j=4096j,\quad 1\le j\le8 .
\]
The eight amplitudes computed directly from the angular Fourier variation all agreed with (X5). The sixteen output pairs, nine frequency groups and eight sample values gave 1,152 exact matches to (X6), including the off-group zeros. The resulting \(16\times72\) matrix had exact rank 16 and 128 nonzero entries. These rational matrices test the convolution and sign formulas only. The global independence conditions on the actual algebraic reference and the large-\(K\) bounds use the proof above and below.

## 3. Poles, filters and the determinant

At fixed \((h,H)\), one endpoint label determines the other. The two disjoint horizontal ranges distinguish their roles. Write \(s_k=(Gk)_1+n\). Then \(U=-q((G_{11}+1)q+2s_k)\). Its nonzero root \(q_*=-2s_k/(G_{11}+1)\) is simple, and no other endpoint has that root by linear independence of the first-row entries of \(G\) with 1. This includes endpoints at the same horizontal vector and distinct angular frequencies.

For every row the identities
\[
                     W=X+V-2q,\qquad Z=Y+U-2q
\]
show how to clear a **single** factor of \(G_{11}+1\) after substitution of any selected \(q_*\). Only the constant energy differences involve \(G_{22}\). Its coefficient in each cleared polynomial is \(\pm(G_{11}+1)(k_2'^2-l_2'^2)\), nonzero by the disjoint second-coordinate ranges. The remaining terms use only first-row entries and rational coefficients. The degree is at most two after clearing, so quadratic independence applies to every such evaluation. All \(W,Z\) remain nonzero there.

In the row with its own \(U\) vanishing, multiplication by \(U\) leaves the nonzero factor \(-d_k z_k(1/X+1/Z)\) up to the common normalization. Both bilinear terms are nonzero by (X1). Since \(Z=Y-2q_*\), the sum \(X+Z=-2(n+r+1+q_*)\) cannot vanish, by the nonzero coefficient of \(G_{12}\) in the contrary relation. Thus there is a genuine pole unique to the row. Clearing \(U,V,W,Z\) over a group of \(s\) rows yields a polynomial of degree at most \(8s\), since the rational numerators have degree at most two. The \(q_j\) samples outnumber the required degree plus one. The distinct integral sample nodes have separation at least one, and all relevant node and pole sizes are polynomial in \(K\). Lagrange interpolation and evaluation at the separate poles therefore cost at most \(\exp(C s\log K)\), including the product of the nonvanishing cleared factors. The worst group has \(s=O(K^d)\). Converting max norms to Euclidean norms loses only polynomial factors.

The replacement by simple even projections still holds with the new high-order zero at multiplier zero. Each path contributing to the mixed variation has at most two differentiated resolvent insertions. A repeated energy requires at most two energy derivatives of the scalar multiplier. Low residues cancel by the prescribed matched jets. After the one background and one test shift, each frequency component either has returned to the \(O(K)\) list or has size at least \(K^{d+5}/2\) in the relevant horizontal or angular index. In the latter event the heat exponent dominates \(\exp(C H_*)\), the polynomially many paths and all inverse-polynomial energy denominators. The projection replacement error is therefore negligible compared with the lower bound \(\exp(-C K^d\log K)\) on the least row singular value. A lone large shift still gives **exact** zero at bidegree \((\alpha^2,\delta^0)\) in each directional derivative.

The number of sums \((h,H)\) is \(O(K^d)\), and there are \(O(K^d)\) samples, giving \(O(n_0)\) columns. Cauchy–Binet costs at most \(\exp(O(n_0))\) to choose one full minor. The coefficient at \(\alpha^{2n_0}\delta^{n_0}\) must use the mixed coefficient in each entry, since all entries begin at order two in \(\alpha\) and their order-two term is divisible by \(\delta\). Squaring therefore gives (X7). The vector fields coincide with differentiation of the horizontal matrix exponential at every reference-family parameter. This matters for the coefficient identity when the base metric varies.

## 4. Transferring the cover uniformly in time

For fixed \([\tau_-,\tau_+]\subset(0,\infty)\), the complete multiplier list through energy \(E_*\) has length \(M_*=O(E_*^{d/2})=o(L_0)\), uniformly on the chosen small real neighborhood by comparison of the energy and mass forms. It includes the unit, and repeated nodes are permitted. For every nonzero term of a reference polynomial \(p_a\), its exponent \(j\) satisfies \(L_0\le j\le C L_0\). After dividing \(p_a(t^{1/\tau})\) by \(t^{r_0}\), the exponents \(j/\tau-r_0\) are uniformly bounded below by \(L_0/(2\tau_+)\), and \(r_0\ge1\) eventually. Thus all needed derivatives in \(t\) extend continuously to zero, as do their derivatives in \(\tau\). The latter cost at most polynomial factors beyond \((C L_0)^{M_*+2}\) by differentiating the falling factorial and using the residual positive power to absorb \(|\log t|\).

The integral formula for divided differences on barycentric simplices differentiates once in an individual node by introducing a simplex coordinate and the next scalar derivative. It remains valid when nodes coalesce. Thus the interpolated coefficient sums and Lipschitz constants are bounded by \(\exp(C H_*)\), since \(M_*\log L_0=o(H_*)\). Interpolation gives exact agreement through \(E_*\). Above it the common factor \(t^{r_0}\) gives the error bound
\[
           \exp(C H_*-\tau_- r_0 E_*)\le \exp(-cR).
\]
The same estimate with a smaller positive \(c\) holds after the other filter, the bounded middle multiplier and the Euclidean norm over all output entries. The resulting polynomial in the available heat step has only positive integer powers and degree \(O(L_0)\le R\) eventually.

All interpolations use **one** finite node list and one time. Gridding these common parameters adds logarithmic cost \(O((1+E_*^{d/2})R)=o(R^2)\), even after allowing all possible list lengths. The ambient line cover already costs \(O(R^2)\) in the logarithm. Its radius and the interpolation-grid radius still give an exponential covering radius after the coefficient and Lipschitz losses because \(H_*=o(R)\). This argument only bounds the image of the fixed time-one filtered entries. No smoothness of a selected time as a function of the metric is needed, and no interpolation polynomial depending on unknown moving nodes is analytically continued.

For \(d=3\) the exponents of \(K\) in \(E_*^{d/2}, L_0,H_*,R,n_0\) are respectively \(25/8,13/4,21/4,16/3,6\), strictly ordered. In every \(d\ge3\), \(H_*=o(R)\), \(R=o(n_0)\) and \(K^d\log K=o(R)\). The full simple-branch path then uses the same time-one holomorphic estimates as GE. The horizontal and angular perturbations preserve the two inversions on the split family, allowing passage to the simple even branch there. Inverse-polynomial parameter radii cost only \(O(n_0\log K)\) in coefficient extraction. This verifies the contradiction to (X7).

Finally, the exceptional set allowing some time in a fixed compact interval is relatively closed on the simple-first region by joint continuity, sign invariance and compactness of the interval. Its empty interior is what the common cover proves. The countable interval exhaustion and countable line bounds therefore give one residual set for all \(\tau>0\). The argument does not take an uncountable intersection of fixed-time residual sets.
