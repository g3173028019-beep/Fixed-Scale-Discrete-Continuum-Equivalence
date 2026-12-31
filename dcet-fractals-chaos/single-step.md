# A fixed-time dimension theorem by weighted Taylor coefficients

One can avoid spectral interpolation entirely when enough independent coordinates are directly observed. A finite-dimensional space of low-frequency functions expands under the observed multiplications in a quantitative sense. The expansion survives one heat step with a loss exponential in the square of the current word depth. Multiplying these losses over the successive depths gives the cubic precision exponent.

## 1. Result

Use the positive finite readout and notation of [the depth theorem](spatial-extension.md), at **one fixed time** \(t>0\). Write \(K=e^{-t\Delta}\), \(L=\log(1/\delta)\). Let \(M\) be a closed connected real analytic Riemannian manifold. Assume the single inclusion
\[
                   W_j\subset V_{C(1+j)}.                      \tag{A1}
\]
Suppose \(r\ge1\) functions in the real linear span of the observed band have independent differentials at some point. Then
\[
       N_{\rm lin}(\delta)\gtrsim L^{r/3},\qquad
       \mathcal H(\delta)\gtrsim L^{1+r/3},\qquad
       s(\delta)\gtrsim L^{r/3}.                               \tag{A2}
\]
Only ordinary word probabilities of length \(O(L^{1/3})\) are needed in the site lower bound, which permits arbitrary finite hidden Markov models.

In particular if (F1) of the depth theorem holds with \(d=r\), its full conclusion (F2) and the diameter bounds hold at a single time. There is **no hypothesis on separation of energies, number of neighbors, spectral multiplicities, or a group action** in this implication. In the full-rank bounded-overlap setting where the letters already have independent differentials in all directions, [AQ](../dcet21/lead_analytic.md) and [SC](../dcet22/lead_scale.md) supply analyticity and (F1), respectively. The argument does not assume that individual spectral levels can be selected from the measurements.

## 2. Quantitative expansion under the observed multipliers

Let \(a=\dim M\), and choose analytic coordinates \(z_1,\ldots,z_a\) centered at the regular point with first \(r\) entries the independent observed functions minus their values there. We also write \(z_i\) for the corresponding global band functions when \(i\le r\). For every integer \(k\ge1\), take any \(N\)-dimensional real subspace \(E\subset W_k\), \(N>0\). Consider
\[
   T:E^{r+1}\longrightarrow W_{k+1},\qquad
   T(v_0,\ldots,v_r)= v_0+\sum_{i=1}^r z_i v_i .
\]

**Expansion lemma.** There are constants \(c,C_1>0\), independent of \(E,k\), such that at least \(N+cN^{1-1/r}\) singular values of \(T\) exceed \(e^{-C_1k^2}\).

**Quantitative Taylor map.** Write \(v=\sum_{\alpha\in\mathbb N_0^a}v_\alpha z^\alpha\) locally. After a common fixed rescaling of coordinates, all unit vectors in \(W_{k+1}\) satisfy
\[
     |v_\alpha|\le e^{C_2 k}2^{-|\alpha|_1},\qquad
     \max_{|\alpha|_1\le C_3 k}|v_\alpha|\ge e^{-C_3 k}.         \tag{A3}
\]
For completeness, use the analytic spectral continuation estimate and finite-ball propagation of [QV §2](../dcet22/uv_ore.md). By (A1) spectral sums here have holomorphic extensions of supremum \(\le e^{Ck}\) on fixed complex neighborhoods from a finite atlas. Cauchy's inequality on a coordinate polydisk of radii two gives the first bound. On a smaller fixed ball at the chosen point the complex supremum is at least \(e^{-C'k}\). Indeed a smaller bound propagates along a fixed finite chain of overlapping balls by the three-circle inequality, with a fixed positive exponent, contradicting \(\|v\|_2=1\) if \(C'\) is large. Take this ball inside the polydisk of radii \(1/2\). The Taylor tail beyond \(C_3 k\) is smaller than half the lower bound for \(C_3\) large, and the sum of the absolute monomial weights there is at most \(2^a\). This proves the second bound after increasing \(C_3\).

For a constant \(B\ge1\) to be chosen, and \(\theta\in[Bk,2Bk]^a\), use the weighted map
\[
       J_\theta v=(e^{-\theta\cdot\alpha}v_\alpha)_\alpha
                  \in\ell^2(\mathbb N_0^a).
\]
By (A3), for fixed \(C_4\) independent of \(B\),
\[
       e^{-C_4 Bk^2}\|v\|\le\|J_\theta v\|
                       \le e^{C_4 k}\|v\|,\qquad v\in W_{k+1}.    \tag{A4}
\]
Multiplication by \(z_i\) becomes exactly \(e^{-\theta_i}S_i\), where \(S_i\) is the unilateral shift by the \(i\)-th unit vector. All shifts act on the full coefficient space, with no upper truncation.

**Concentration in a coordinate basis.** Let \(P=P_\theta\) be the orthogonal projection onto \(J_\theta E\), \(p_\alpha=P_{\alpha\alpha}\), and \(X_i\) the diagonal operator with entries \(\alpha_i\). There is a constant \(C_5\) independent of \(B\) such that
\[
                    0\le\operatorname{tr}(X_iP)\le C_5 kN .
\]
In fact each unit vector in \(J_\theta E\) has coordinates bounded by \(e^{C_4 Bk^2+C_2 k-Bk|\alpha|_1}2^{-|\alpha|_1}\) by (A3)–(A4). Beyond a sufficiently large constant times \(k\), the first absolute moment of its squared tail is bounded by a fixed constant. Sum over an orthonormal basis.

Differentiating the projection onto the range of a full-column-rank matrix with column derivative \(-X_i\) times that matrix gives
\[
    \partial_{\theta_i}P=-(I-P)X_iP-PX_i(I-P),\qquad
    -\partial_{\theta_i}\operatorname{tr}(X_iP)
                      =2\|(I-P)X_iP\|_{\rm HS}^2 .
\]
The exponential tails justify the differentiations, or one can differentiate the finite Gram inverse of the \(N\) columns. Average over the box of \(\theta\)'s, integrating each derivative first along its own coordinate. Some \(\theta\) satisfies
\[
 \begin{split}
  \sum_\alpha p_\alpha(1-p_\alpha)
    &=\sum_{\alpha\ne\beta}|P_{\alpha\beta}|^2\\
    &\le \sum_i\|[X_i,P]\|_{\rm HS}^2
      =2\sum_i\|(I-P)X_iP\|_{\rm HS}^2
      \le a C_5 N/B .
 \end{split}                                                     \tag{A5}
\]
The inequality uses the integer distance between distinct indices, and the sum here uses **all** chart coordinates. Fix \(B\) so the last expression is at most \(N/4\). The choice of \(\theta\) can depend on \(E\).

**Boundary in the observed directions.** Extend \(p\) by zero to \(\mathbb Z^a\). Since \(\sum p_\alpha=N\), at least \(N/2\) of that mass is on \(p_\alpha\ge1/2\), by (A5). For \(0<u<1/2\) the finite set \(F_u=\{\alpha:p_\alpha>u\}\) therefore has size at least \(N/2\). Its total boundary in the first \(r\) directions is at least \(2r|F_u|^{1-1/r}\). Indeed a finite nonempty set \(F\subset\mathbb Z^r\) has at least two boundary differences for each nonempty line in each coordinate direction. The product of its \(r\) coordinate-deletion projection sizes is at least \(|F|^{r-1}\). To see this, a uniform point of \(F\) has entropy \(\log|F|\). By the chain rule and monotonicity under conditioning the sum of the \(r\) projected entropies is at least \((r-1)\log|F|\), and each is bounded by the log of its support size. Arithmetic-geometric averaging proves the boundary estimate. Apply this on each nonempty fiber of the last \(a-r\) coordinates and sum, using subadditivity of the power \(1-1/r\). For \(r=1\) each nonempty fiber contributes at least two.

Integrating the boundary differences in \(u\) gives
\[
     \sum_{i=1}^r\sum_\alpha |p_\alpha-p_{\alpha-e_i}|
                    \ \ge\ c_r N^{1-1/r}.                       \tag{A6}
\]
On the other hand this sum is at most \(\sum_{i\le r}\|P-S_iPS_i^*\|_1\), with \(\|\cdot\|_1\) denoting trace norm, by taking diagonals.

**Return to singular values.** Let \(N+s\) be the number of singular values of \(T\) above \(\varepsilon=e^{-C_1k^2}<1\). The identity input guarantees \(s\ge0\). Let \(F\subset W_{k+1}\) be their left singular space. Each unit vector in \(E\), and each product \(z_i v\) with \(v\) a unit vector of \(E\), is within \(\varepsilon\) of \(F\). Write \(Q\) for the projection onto \(J_\theta F\). By (A4) and the shift identity,
\[
   \|(I-Q)P\|,\quad \|(I-Q)S_iPS_i^*\|
     \ \le\ \varepsilon\exp(C_4Bk^2+C_4 k+2Bk)=:\eta .
\]
For either rank-\(N\) projection \(P'\) on the left, the positive part of \(P'-Q\) has rank at most \(N\) and norm at most \(2\eta+\eta^2\). Indeed \(\|P'v\|\le\|Qv\|+\eta\|v\|\) by taking adjoints in the preceding bound. As \(\operatorname{tr}(P'-Q)=-s\), it follows that \(\|P'-Q\|_1\le s+6N\eta\) for \(\eta\le1\). Therefore (A6) gives
\[
                   c_r N^{1-1/r}\le 2rs+12rN\eta .
\]
Here \(N\le C(1+k)^a\) by (A1) and Weyl counting. Choosing \(C_1\) sufficiently large after fixing \(B\) absorbs the last term for every \(k\ge1\), proving the expansion lemma.

## 3. Iterating at one positive time

Start with \(E_1=\mathbb R1\subset W_1\). Given \(E_k\), take \(F\) as in the expansion lemma and set \(E_{k+1}=KF\subset W_{k+1}\). Heat has smallest singular value at least \(e^{-C_6 k^2}\) on \(W_{k+1}\) by (A1). Hence \(N_k=\dim E_k\) satisfies
\[
       N_{k+1}\ge N_k+cN_k^{1-1/r},\qquad N_k\gtrsim k^r .
\]
The second inequality follows by induction with a small leading constant, or by taking \(r\)-th roots. The spaces need not be nested.

Every unit vector of \(E_{k+1}\) equals \(K(v_0+\sum_i z_i v_i)\) with \(v_i\in E_k\) and \(\sum_i\|v_i\|\le e^{C_7 k^2}\). Indeed invert \(K\) on \(KF\), then take the singular inverse of \(T\) on \(F\). The unit and each \(z_i\) have fixed likelihood expansions. Thus every unit vector of \(E_m\) is exactly a combination of unnormalized prediction words of length \(m-1\), with coefficient sum
\[
           \exp\!\left(O\!\left(\sum_{k<m}k^2\right)\right)
                       = e^{O(m^3)}.                            \tag{A7}
\]
There is one \(K\) after every insertion. The linear combinations are chosen entirely from the smooth system, with no requirement that the hidden model identify any of its eigenvectors.

Take \(m=\lfloor c' L^{1/3}\rfloor\) with a sufficiently small fixed \(c'>0\). The coefficient cost can be made \(\le e^{L/4}\). Each unnormalized word is its probability times a normalized prediction. Any linear approximation of all predictions to error \(\delta\) therefore approximates the unit sphere of \(E_m\) to error \(<1\), giving the first bound in (A2). In the centered subspace \(E_m\cap1^\perp\), of dimension at least \(N_m-1\), each unit vector has a real expansion in predictions of coefficient sum in absolute value \(\le e^{L/4}\), with signed sum zero by integration. Splitting by sign shows that the difference of the convex prediction hull with itself contains the radius \(e^{-L/4}\) ball of that subspace. A cover of the hull by \(J\) radius-\(\delta\) balls supplies a cover of the difference by \(J^2\) radius-\(2\delta\) balls. The volume bound gives \(\log J\gtrsim N_m L\).

Finally pair the expansions of an orthonormal basis of \(E_m\) across a central blank, reversing the left half. The smooth matrix is the identity by reversibility. Summing out the blank costs only the alphabet size. Absolute word errors \(\delta\) thus perturb the entries by \(O(e^{-L/2})\), which is \(o(1)\) in operator norm since \(N_m\) grows at most polynomially in \(m\). Conditioning on the hidden state at the cut bounds the comparison matrix rank by its number of states. This proves (A2).

## 4. Scope

If direct letter rank \(r\) is smaller than the rank of the full gradient algebra, the lower exponent here counts only \(r\). In particular the Taylor shifts implement directly observed multiplication, and do not automatically implement a double commutator with the Laplacian. The single-time sufficient condition (F5) and the interval construction in [the depth theorem](spatial-extension.md) remain relevant in that case. The present construction also does not provide short local constant selectors for the critical spatial jump bound. Its new conclusion concerns the full precision, entropy and site exponents when the coordinates are directly observed.
